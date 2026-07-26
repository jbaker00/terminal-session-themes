#!/usr/bin/env python3
"""Install the .terminal profiles in this repo into Terminal.app.

Terminal.app rewrites its whole preference file when it quits, so anything
written while it is running is lost. This script refuses to run in that case.

    python3 install.py                 # install every profile
    python3 install.py 7 17            # install only profiles 7 and 17
    python3 install.py --list          # show what is in the repo
    python3 install.py --min-font 16   # raise any profile below 16pt on the way in
"""

import argparse
import glob
import os
import plistlib
import re
import subprocess
import sys
import time

DOMAIN = "com.apple.Terminal"
REPO = os.path.dirname(os.path.abspath(__file__))
PROFILES = os.path.join(REPO, "profiles")


def deref(objs, value):
    return objs[value.data] if hasattr(value, "data") else value


def font_of(blob):
    """Return (name, size, archive, font_dict) for an archived NSFont blob."""
    arch = plistlib.loads(blob)
    objs = arch["$objects"]
    for obj in objs:
        if isinstance(obj, dict) and "NSSize" in obj and "NSName" in obj:
            return deref(objs, obj["NSName"]), obj["NSSize"], arch, obj
    return None, None, arch, None


def leading_number(path):
    """Sort '9 MAC codex' before '10 MAC zsh' instead of after it."""
    match = re.match(r"(\d+)", os.path.basename(path))
    return (int(match.group(1)) if match else 9999, os.path.basename(path))


def load_profiles(filters):
    found = []
    for path in sorted(glob.glob(os.path.join(PROFILES, "*.terminal")), key=leading_number):
        stem = os.path.basename(path)[: -len(".terminal")]
        if filters and not any(stem.split()[0] == f or f.lower() in stem.lower()
                               for f in filters):
            continue
        with open(path, "rb") as handle:
            found.append((stem, plistlib.load(handle)))
    return found


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("filters", nargs="*", help="profile numbers or name fragments")
    parser.add_argument("--list", action="store_true", help="list profiles and exit")
    parser.add_argument("--min-font", type=float, metavar="PT",
                        help="raise any profile below PT to PT while installing")
    parser.add_argument("--no-backup", action="store_true", help="skip the prefs backup")
    args = parser.parse_args()

    profiles = load_profiles(args.filters)
    if not profiles:
        sys.exit("no matching profiles in %s" % PROFILES)

    if args.list:
        for stem, plist in profiles:
            name, size, _, _ = font_of(plist["Font"])
            print("%-22s installs as %-22s %s %gpt" % (stem, plist["name"], name, size))
        return

    if subprocess.run(["pgrep", "-x", "Terminal"], capture_output=True).returncode == 0:
        sys.exit("Terminal.app is running — quit it first, or it will overwrite these "
                 "settings when it exits.\n(Or just double-click the .terminal files in "
                 "profiles/ to import them one at a time.)")

    exported = subprocess.run(["defaults", "export", DOMAIN, "-"], capture_output=True)
    prefs = plistlib.loads(exported.stdout)
    settings = prefs.setdefault("Window Settings", {})

    if not args.no_backup:
        backup = os.path.expanduser(
            "~/terminal-prefs-backup-%s.plist" % time.strftime("%Y%m%d-%H%M%S"))
        with open(backup, "wb") as handle:
            plistlib.dump(prefs, handle, fmt=plistlib.FMT_XML)
        print("backup: %s\n" % backup)

    for stem, plist in profiles:
        profile = {k: v for k, v in plist.items() if k != "type"}
        if args.min_font:
            name, size, arch, font = font_of(profile["Font"])
            if font is not None and size < args.min_font:
                font["NSSize"] = args.min_font
                profile["Font"] = plistlib.dumps(arch, fmt=plistlib.FMT_BINARY)
                print("  %s: %s %gpt -> %gpt" % (stem, name, size, args.min_font))
        settings[profile["name"]] = profile
        print("installed %s" % profile["name"])

    staged = os.path.join(REPO, ".prefs-staged.plist")
    with open(staged, "wb") as handle:
        plistlib.dump(prefs, handle, fmt=plistlib.FMT_XML)
    subprocess.run(["defaults", "import", DOMAIN, staged], check=True)
    os.remove(staged)
    print("\nDone. Open Terminal > Settings > Profiles to pick one.")


if __name__ == "__main__":
    main()

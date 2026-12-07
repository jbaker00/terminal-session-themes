# Terminal session themes

22 profiles for the built-in **Terminal.app** on macOS. Dark palettes tuned for
long coding sessions, a colour-per-machine "session set" so a glance at a window
tells you which host you're on, and light-on-colour "deck" themes for terminals
read from across the room.

Every profile uses **JetBrains Mono at 14pt or larger**, and every ANSI colour
is contrast-checked against its own background — see
[Readability rules](#readability-rules).

```sh
git clone https://github.com/jbaker00/terminal-session-themes.git
cd terminal-session-themes
osascript -e 'quit app "Terminal"'   # Terminal rewrites its prefs on quit
python3 install.py
```

Or skip the script entirely and double-click any file in `profiles/` — Terminal
imports it directly.

## Profiles

| # | Profile | Background | Foreground | Size |
|---|---------|-----------|------------|------|
| 1 | Tokyo Night | `#1A1B26` | `#C0CAF5` | 14pt |
| 2 | Catppuccin Mocha | `#1E1E2E` | `#CDD6F4` | 14pt |
| 3 | Gruvbox Dark | `#1D2021` | `#EBDBB2` | 14pt |
| 4 | Nord | `#2E3440` | `#D8DEE9` | 14pt |
| 5 | Dracula | `#282A36` | `#F8F8F2` | 14pt |
| 6 | Claude Vibe | `#1E1B18` | `#EDE6DC` | 15pt |
| 7 | Claude Signal | `#12171A` | `#E8EEF2` | 15pt |
| 8 | MAC claude | `#1F1409` | `#F1E3CC` | 15pt |
| 9 | MAC codex | `#0D1022` | `#DCE2FF` | 15pt |
| 10 | MAC zsh | `#10181F` | `#D8E1EA` | 15pt |
| 11 | Pi4 claude | `#220B10` | `#FFE0E4` | 15pt |
| 12 | Pi4 openclaw | `#1F1022` | `#F2DCFF` | 15pt |
| 13 | Pi4 ssh | `#14172E` | `#DDE6FF` | 15pt |
| 14 | Pi5 claude | `#241206` | `#FFE8D5` | 15pt |
| 15 | Pi5 openclaw | `#061A1B` | `#D8FFF7` | 15pt |
| 16 | Pi5 ssh | `#0C1C11` | `#E3F6DF` | 15pt |
| 17 | C64 Claude | `#5B4CC0` | `#F4EFD0` | 15pt |
| 18 | Teal Deck | `#1F6F6B` | `#F2F7F5` | 15pt |
| 19 | Plum Deck | `#7E4F90` | `#F9F2FA` | 15pt |
| 20 | Forest Deck | `#3E6B3A` | `#F2F8EF` | 15pt |
| 21 | Slate Deck | `#5A6472` | `#F5F7FA` | 15pt |
| 22 | Rust Deck | `#8A4A34` | `#FBF3EF` | 15pt |
| 23 | IBM 3090 | `#000000` | `#33FF33` | 18pt |

**1–5** are the well-known community palettes, ported to Terminal.app.

**6–16** are the session set: one colour per machine and per tool, so an open
window says at a glance where the shell is actually running. Warm browns are
the local Mac, reds and purples one Raspberry Pi, oranges and greens another.
The names describe the sessions they were built for, but the profiles are
nothing but colours and a font — no commands, no hostnames, nothing to edit
before use. Rename them to match your own machines.

**17–22** are the deck themes: mid-tone coloured backgrounds instead of near
black, for a terminal on a wall display or a second monitor read at a distance.

**23** is an IBM 3270 display-station look from the 3090 era: phosphor green on
black, the full 3279 colour set, a blinking block cursor and an 80×24 window.
It uses the free `3270` font (`brew install --cask font-3270`); without it
Terminal falls back to its default monospace font.

![IBM 3090](screenshots/ibm_3090.png)

## Readability rules

Two rules are enforced across profiles 6–22, both learned from staring at CLI
agent output all day.

**No colour lands on a near-identical background.** Every ANSI slot is checked
against its background with the WCAG contrast formula and lifted until it
passes. Two slots break constantly in ported themes:

- **ANSI 0** — in most upstream palettes, colour 0 *is* the background colour, a
  1.00:1 ratio. Anything that draws plain "black" text renders invisible. Here
  it is held at ≥ 4:1.
- **ANSI 8** — bright black is where CLI tools put hints, secondary labels and
  status lines. Held at ≥ 4.5:1.

**A 14pt floor.** Terminal's stock profiles ship at 10–12pt, which is a squint
on a Retina display. Nothing here goes below 14.

Check any installed profile by eye — this prints all 16 ANSI slots, and a
missing line means an invisible one:

```sh
for i in $(seq 0 15); do printf '\033[38;5;%dm%3d ████ the quick brown fox\033[0m\n' "$i" "$i"; done
```

## Requirements

- macOS, with the built-in Terminal.app
- [JetBrains Mono](https://www.jetbrains.com/lp/mono/) —
  `brew install --cask font-jetbrains-mono`. Without it the profiles still
  import and macOS substitutes a default monospace font.

## install.py

```sh
python3 install.py                 # install all 22
python3 install.py 7 17            # just those numbers
python3 install.py --list          # show profiles, fonts and sizes
python3 install.py --min-font 16   # bump anything smaller on the way in
```

It backs up your existing Terminal preferences to
`~/terminal-prefs-backup-<timestamp>.plist` before writing, and refuses to run
while Terminal is open — Terminal rewrites its preference file from memory when
it quits, which is the most common way edits like these get silently lost.
Restore a backup with:

```sh
defaults import com.apple.Terminal ~/terminal-prefs-backup-<timestamp>.plist
```

Installing never deletes profiles. A name collision overwrites that one profile
and leaves the rest alone.

## Credits

Profiles 1–5 adapt palettes from
[Tokyo Night](https://github.com/enkia/tokyo-night-vscode-theme),
[Catppuccin](https://github.com/catppuccin/catppuccin),
[Gruvbox](https://github.com/morhetz/gruvbox),
[Nord](https://github.com/nordtheme/nord) and
[Dracula](https://github.com/dracula/dracula-theme). Those colour schemes belong
to their original authors and are used under their own terms — see each project.
Everything else here, including the contrast work, the session palettes and the
tooling, is MIT licensed.

## License

[MIT](LICENSE)

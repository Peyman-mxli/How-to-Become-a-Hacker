# Wave Terminal — workspaces, layout and themes

[Lesson](../12-The-Terminal-Emulator.md)

## Interface components
Terminal block runs shell; performance widget displays sampled system metrics; browser widget renders web pages; file preview/editor opens paths; tips and help expose workflow guidance; AI sidebar offers model-dependent assistance. Workspaces separate sets of tabs; tabs organize tiled blocks. Resize via mouse/keyboard, drag to rearrange, magnify a selected block using installed keybindings. Source Ctrl+M may differ from current defaults. Current docs distinguish macOS Cmd and Windows/Linux Alt; consult actual shortcuts instead of assuming a global key mapping. Workspace separation is not a security sandbox.

## Optional lab B — workspace plan
Create a fictional HTB workspace: terminal left, documentation right, synthetic notes below, performance widget only when useful. Separate personal and project workspaces. Keep text contrast, font size and navigation accessible. Compare number of context switches, not number of monitors. No actual workspace created.

## Optional lab C — safe file preview
In an already installed Wave Linux shell:
```bash
root=$(mktemp -d) || exit 1
cd "$root" || exit 1
printf '%s\n' 'Synthetic training note' > note.txt
wsh view .
wsh view note.txt
```
mktemp isolates directory, printf writes fixed text, dot denotes current directory. view opens file/directory block in supported Wave context. Edit only scratch note, save and verify cat note.txt. Avoid changing real .bashrc, which runs shell initialization and can break login. No command run.

## Optional lab D — theme and settings plan
wsh editconfig opens general settings, wsh editconfig termthemes.json opens theme file when supported. Back up actual files before editing; merge rather than replace existing JSON; inspect current schema. Example original minimal named palette (not copied HTB artwork or exact source palette):
```json
{
  "training-night": {
    "display:name": "Training Night",
    "background": "#172333",
    "foreground": "#E3EAF2",
    "green": "#79D9A0",
    "red": "#FF7777",
    "selectionBackground": "#35506A"
  }
}
```
Theme entry name is lookup key; display:name is UI label; colors use hexadecimal RGB. ANSI normal/bright colors affect CLI output; foreground/background and selection/cursor colors affect readability. Verify supported theme keys and fallbacks. Use built-in theme picker after validation. For browser default URL, source web:defaulturl can be set to https://academy.hackthebox.com/ in applicable versions; current schema must be checked. Do not overwrite full settings or add credentials.

wsh setbg ~/Pictures/training.jpg sets tab background from an existing owned image (placeholder). Quote paths with spaces. Current background docs describe options including --print and opacity. Use an image you own or have license for; source wallpaper is linked externally, not copied or downloaded. Restore theme/background using prior settings or UI default. No actual changes.

## Troubleshooting
wsh missing: use supported Wave shell integration, not random executable. Invalid JSON: restore backup and validate syntax; keys may be release-dependent. Slow UI: close unused widgets/AI/browser, compare actual resource use. Browser loading failure: verify URL and network; never bypass TLS. No runtime test.
## References — reviewed December 13, 2026
- [Alacritty](https://alacritty.org/), [configuration](https://alacritty.org/config-alacritty.html)
- [Ghostty features](https://ghostty.org/docs/features), [installation](https://ghostty.org/docs/install/binary)
- [Wave download](https://www.waveterm.dev/download), [getting started](https://docs.waveterm.dev/gettingstarted)
- [Wave configuration](https://docs.waveterm.dev/config), [customization](https://docs.waveterm.dev/customization), [backgrounds](https://docs.waveterm.dev/tab-backgrounds), [keybindings](https://docs.waveterm.dev/keybindings), [widgets](https://docs.waveterm.dev/widgets)
- [wsh reference](https://docs.waveterm.dev/wsh-reference), [Wave AI](https://docs.waveterm.dev/waveai), [telemetry](https://docs.waveterm.dev/telemetry)

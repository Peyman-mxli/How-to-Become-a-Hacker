# Ghostty — local splits, configuration and ANSI themes

[Lesson](../14-The-Multiplexer.md)

Ghostty is a terminal emulator with local tabs/splits, not a remote session server. It requires supported GUI/display and native package compatibility. Source uses snap install ghostty --classic, historical v1.1.3. Current Snap Store documents sudo snap install ghostty --classic; publisher listed Ken VanDine. Classic confinement allows wider access. Review snap info ghostty and official installation docs; no install needed on headless VPS or current Windows/WSL.

## Configuration
Typical Linux file ~/.config/ghostty/config (check installed version and XDG paths). Ghostty config is key = value text, not Bash. Use ghostty +show-config --default --docs for documented options where supported. Keybindings associate trigger and action such as new_split:right, goto_split:left, toggle_split_zoom and reload_config; inspect installed action names before assigning. The source screenshot contents are described but not transcribed; do not invent its exact keybindings. Third-party [Zerebos generator](https://ghostty.zerebos.com/) can generate config; review output and never paste private details. No site interaction.

## Source theme analysis
Source 16-entry palette represents indices 0–7 black/red/green/yellow/blue/magenta/cyan/white and 8–15 bright equivalents. Hex triplets specify RGB; actual colors may intentionally differ from names. background defines default canvas; foreground default text; cursor-color cursor fill; cursor-text text under cursor; selection-background and selection-foreground selected text. Palette can affect CLI output but is not a security signal. Source places vim HackTheBox in parent after mkdir themes; theme must be saved in themes folder for lookup. Theme selection uses theme = NAME.

## Optional lab D — original theme plan
Create a new scratch text file (not existing config), with original example:
```text
palette = 0=#172333
palette = 1=#ef7777
palette = 2=#85ce9a
palette = 3=#efce82
palette = 4=#76a9ee
palette = 5=#c8a0ed
palette = 6=#78caca
palette = 7=#dce3ed
background = #172333
foreground = #dce3ed
cursor-color = #85ce9a
cursor-text = #172333
selection-background = #35506a
selection-foreground = #ffffff
```
Only if using an existing supported Ghostty instance, back up config and check actual XDG path; put unique new theme under themes/TrainingNight, then select theme = TrainingNight. ghostty +list-themes lists available themes. Apply using version-appropriate reload and restore backup if needed. No files written to learner config. Theme sample partial palette leaves bright defaults; source defines all 16.

## Optional lab E — compare local and remote work
Draw two Ghostty/Wave splits with local manual and remote SSH; after disconnect remote process may end. Compare with a tmux session started on remote host and reattach to same surviving server. No actual SSH or install. No performance benchmarks or source screenshots independently inspected.
## References (reviewed December 13, 2026)
- [tmux Getting Started](https://github.com/tmux/tmux/wiki/Getting-Started), [manual](https://man.openbsd.org/tmux)
- [Ghostty configuration](https://ghostty.org/docs/config), [themes](https://ghostty.org/docs/features/theme), [options](https://ghostty.org/docs/config/reference), [Snap package](https://snapcraft.io/ghostty)
- [TPM](https://github.com/tmux-plugins/tpm), [plugin paths](https://github.com/tmux-plugins/tpm/blob/master/docs/changing_plugins_install_dir.md)
- [Catppuccin](https://github.com/catppuccin/tmux), [status line](https://github.com/catppuccin/tmux/blob/main/docs/reference/status-line.md)

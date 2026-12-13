# 14 — The Multiplexer

Module 12 | Section 14/22 | December 13, 2026

[Module index](README.md) · [Session management](Guides/Tmux-Sessions-Windows-and-Panes.md) · [Ghostty](Guides/Ghostty-Splits-and-Themes.md) · [Plugins](Guides/Tmux-Plugin-Manager-and-Themes.md) · [Configuration analysis](Guides/Tmux-Configuration-and-Status-Bar.md) · [Commands](Tools/14-Multiplexer-Commands.md) · [Visual atlas](Assets/14-The-Multiplexer.svg) · [Offline learning](Assets/14-The-Multiplexer-Interactive.html)

## Objectives
Organize concurrent terminals, distinguish local GUI splits from persistent server-side tmux sessions, configure shortcuts and themes, review plugin trust and status formats. Source includes Wave, Ghostty, tmux, TPM, tmux-sensible, five themes and two status plugins. No explicit required graded task or question; completion XP not shown.

## Local versus remote multiplexing
Wave organizes blocks and tabs; Ghostty provides local graphical splits and tabs. Neither local layout alone preserves a remote shell after SSH disconnect. Run tmux on the remote host when persistent remote processes are required. tmux uses a background server, clients, sessions, windows and panes backed by pseudoterminals. One server can manage multiple sessions; sessions are not necessarily separate server processes. Windows can be linked to sessions. Detaching a client leaves the session running while server/processes survive. Reattach from another authorized terminal on the same host and account. Reboot, server termination, resource policy, instance expiry or process exit may destroy state; tmux is not a backup, service manager or persistent storage. Shared sessions allow interacting with the same processes; never share sockets indiscriminately.

## Ghostty
Source Snap installation uses classic confinement and shows historical v1.1.3; actual candidate must be checked. GUI requires a suitable desktop/display; headless VPS need not run it. Custom theme directory is XDG_CONFIG_HOME/ghostty/themes or ~/.config/ghostty/themes. Source makes themes directory but opens HackTheBox in its parent; correct file path is inside themes. Palette indices 0–7 are normal ANSI colors, 8–15 bright variants; background/foreground/cursor/selection settings explained in guide. ghostty +list-themes lists themes; theme = NAME selects one. Third-party Zerebos config generator may be useful but inspect output locally and avoid secrets. No GUI installed.

## Tmux
APT installation example sudo apt install tmux -y; review package candidates and omit automatic confirmation for interactive review. tmux starts client/server as needed. Default prefix Ctrl+b; source changes to Ctrl+Space, then x splits top/bottom (-v) and y left/right (-h); h/j/k/l move left/down/up/right. Prefix+d detaches; tmux ls lists sessions; tmux attach -t NAME reattaches. Source config reload uses tmux source .tmux.conf; explicit absolute path avoids working-directory ambiguity. Reload can execute run-shell and alter active sessions; use separate test server/socket and reviewed config.

## Plugin and theme management
TPM manages plugins declared with @plugin; prefix+I (capital I) installs and reloads. Source paths ~/.tmux/plugins and ~/.config/tmux/plugins are mixed; choose actual installation layout. Catppuccin v2.1.3 is historical source pin; current upstream docs use different examples, and release-specific setup matters. Manual clone/loading and TPM management should follow the exact upstream integration order/path, not be mixed blindly. All five source themes and online/battery plugins covered. The source bootstrap automatically clones and runs scripts when config loads; prefer deliberate reviewed installation. Do not assume plugin indicators prove connectivity, battery health or VPN security.

## Full configuration
Companion guide explains all distinct directives and status fragments, including automatic naming overwritten later by literal Window; window 0 may not exist with base-index 1; mouse duplicate; history-limit 50000 consumes memory and can retain sensitive output; tmux-256color needs terminfo; user options and version-dependent palette names; font glyphs on client; status-format[1] alone does not enable two rows. The external vpn_status.sh is not supplied; do not run unknown commands from status line. Fixed background color is not transparency. Use original minimal configuration instead of copying source verbatim. No claims of runtime compatibility.

## Status
No installation, remote login, live tmux session, config changes or plugin execution on learner system. Optional exercises authored only. Section 11 acceptance remains unverified. Next actual Section 15/22.
## References (reviewed December 13, 2026)
- [tmux Getting Started](https://github.com/tmux/tmux/wiki/Getting-Started), [manual](https://man.openbsd.org/tmux)
- [Ghostty configuration](https://ghostty.org/docs/config), [themes](https://ghostty.org/docs/features/theme), [options](https://ghostty.org/docs/config/reference), [Snap package](https://snapcraft.io/ghostty)
- [TPM](https://github.com/tmux-plugins/tpm), [plugin paths](https://github.com/tmux-plugins/tpm/blob/master/docs/changing_plugins_install_dir.md)
- [Catppuccin](https://github.com/catppuccin/tmux), [status line](https://github.com/catppuccin/tmux/blob/main/docs/reference/status-line.md)

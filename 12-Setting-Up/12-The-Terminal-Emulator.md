# 12 — The Terminal Emulator

Module 12 | Section 12/22 | December 13, 2026

[Module index](README.md) · [Three emulators](Guides/Alacritty-Ghostty-and-Wave-Terminal.md) · [Wave workspaces and customization](Guides/Wave-Terminal-Workspaces-and-Themes.md) · [Wave CLI and safe workflows](Guides/Wave-CLI-and-Productivity.md) · [All 27 wsh commands](Tools/12-WSH-Command-Reference.md) · [Visual atlas](Assets/12-The-Terminal-Emulator.svg) · [Offline learning](Assets/12-The-Terminal-Emulator-Interactive.html)

## Objectives
Distinguish emulator, shell, CLI and multiplexer. Compare Alacritty, Ghostty and Wave; understand installation, themes, tiled blocks, workspaces, shortcuts, file browsing and wsh automation. The supplied lesson has no mandatory questions or graded practical, and no visible XP value.

## Three choices
Alacritty is GPU-rendered OpenGL terminal with minimalist interface and extensive configuration (the lesson's "less customization" is a relative judgment, not absence of options). Ghostty emphasizes speed, native interfaces and integrated tabs/splits on supported platforms; official app docs list macOS/Linux and Windows support as planned. libghostty libraries for Windows are not a native Ghostty app release. Wave combines terminal blocks, web browser, file preview/editor, monitoring, tips/help and AI. Its richer UI can cost resources, but no comparative benchmark was conducted. Wave and Alacritty offer native Windows options. Existing Windows Terminal/WSL suffice; no new VM needed.

## Wave installation and layout
Source Ubuntu example: sudo snap install --classic waveterm, then waveterm. Official Wave docs still list Snap plus platform-specific installers, including Windows MSI/EXE and Linux DEB/RPM/AppImage. Classic confinement grants wider host access than strict snaps; review publisher and privileges. Version 0.11.2 is historical source output, not current recommended version. Use official downloads and matching architecture. On Windows prefer native installer if needed, without reinstalling Ubuntu/WSL. No installation executed.
Workspaces contain tabs and layouts; tabs contain blocks/widgets. Drag/drop and resize blocks; magnify a selected block to focus. Source Ctrl+M shortcut is version-dependent; consult installed shortcuts and current docs (Windows/Linux often Alt rather than macOS Cmd for Wave actions). A single monitor can be helpful, but source's one-screen productivity criterion is opinion, not a rule. Optimize according to task and accessibility.
Six source documentation categories: customization, key bindings, layout, remote connections, widgets and wsh. Themes can be set separately for shell rendering and tab/workspace backgrounds; UI labels vary by release. Built-in browser adds context but does not remove web security risks. AI may access terminal output, widgets and files with configured permissions; never expose secrets, client data or unreviewed commands. AI services may charge separately.

## wsh and customization
wsh is Wave's integration utility, not a general shell, available in supported Wave sessions/connection contexts; outside Wave it may be missing or nonfunctional. Source commands: wsh help lists commands; wsh view . opens a view of current directory, not a text ls; wsh editconfig opens settings; wsh editconfig termthemes.json opens terminal theme config; wsh setbg PATH sets tab image. See all 27 source-listed commands in reference; current versions can add or change commands. For file edits use synthetic scratch files first, not real .bashrc. Source web:defaulturl sets a default browser URL in applicable release; confirm current configuration schema. Use original example theme instead of copying source theme or downloading third-party art. Hex color values define ANSI palette, foreground, background, cursor accent and selection. Back up current config, merge a new named theme, validate JSON, select via UI and restore if necessary. No config applied.

## Status
Optional exercises authored in GitHub only. No software installed, AI account connected, background downloaded, SSH/WSL connection made or system configuration changed. Prior Section 11 question acceptance not independently confirmed. Next actual Section 13/22 after completion.
## References — reviewed December 13, 2026
- [Alacritty](https://alacritty.org/), [configuration](https://alacritty.org/config-alacritty.html)
- [Ghostty features](https://ghostty.org/docs/features), [installation](https://ghostty.org/docs/install/binary)
- [Wave download](https://www.waveterm.dev/download), [getting started](https://docs.waveterm.dev/gettingstarted)
- [Wave configuration](https://docs.waveterm.dev/config), [customization](https://docs.waveterm.dev/customization), [backgrounds](https://docs.waveterm.dev/tab-backgrounds), [keybindings](https://docs.waveterm.dev/keybindings), [widgets](https://docs.waveterm.dev/widgets)
- [wsh reference](https://docs.waveterm.dev/wsh-reference), [Wave AI](https://docs.waveterm.dev/waveai), [telemetry](https://docs.waveterm.dev/telemetry)

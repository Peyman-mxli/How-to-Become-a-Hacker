# Terminal emulators — Alacritty, Ghostty and Wave

[Lesson](../12-The-Terminal-Emulator.md)

## Layer model
A terminal emulator renders text, handles keyboard input, escape sequences, scrollback and often GPU rendering; a shell parses commands and launches programs; a CLI is an interface; a multiplexer such as tmux manages sessions and panes. On Unix a pseudoterminal (PTY) connects applications to terminal I/O; Windows uses different mechanisms including ConPTY. GPU rendering is not accelerated execution of shell commands.

## Alacritty
Minimal cross-platform OpenGL terminal. Windows, Linux, macOS and BSD are supported in official documentation. Use official platform installer or approved distro package. On Debian-family systems check apt-cache policy alacritty, simulate apt-get -s install alacritty, install with sudo apt install alacritty only if available and required. On Windows official MSI/portable release route; review provenance. Verify alacritty --version. Configuration uses TOML; actual paths and keys are version-specific. Example scratch configuration:
```toml
[font]
size = 13.0

[window]
opacity = 1.0
```
Use a new scratch config with alacritty --config-file PATH only when installed; no existing settings overwritten. Terminal UI deliberately does not offer every integrated widget. Use tmux where session management needed.

## Ghostty
GPU-accelerated native terminal with integrated tabs/splits, keybindings and configurable themes. Official app documentation supports macOS and Linux; Windows app support is planned, despite Windows libghostty library builds. Install through current official binary/package or build docs matching distro. Never use packages from unverified sources or disable signature checks merely for this lesson. Check ghostty --version where available; configuration syntax and location from official docs. Example conceptual config: font-size = 13. Use a separate config/test profile according to installed version. No Ghostty Windows app assumed; a Linux GUI via WSLg may have extra compatibility requirements.

## Wave
Open-source cross-platform integrated environment. Native Windows MSI/EXE is available; on supported Linux desktop, official Snap or DEB/RPM/AppImage. Source Snap command: sudo snap install --classic waveterm. Check snap info waveterm and publisher before approving; classic mode allows broad system access. Start waveterm on supported Linux; Windows use installed Start menu application. No new virtualization needed. Existing Windows Terminal remains a viable lightweight option.

## Optional lab A — comparison without install
For a fictional task involving shell, documentation and notes, compare startup time, idle RAM, keyboard navigation, file preview and accessibility. If testing already-installed software, use same shell, task and hardware; record measured values rather than declaring winners. Include a plain terminal plus tmux as alternative. WSL memory usage may differ from native Linux. No benchmark performed.
## References — reviewed December 13, 2026
- [Alacritty](https://alacritty.org/), [configuration](https://alacritty.org/config-alacritty.html)
- [Ghostty features](https://ghostty.org/docs/features), [installation](https://ghostty.org/docs/install/binary)
- [Wave download](https://www.waveterm.dev/download), [getting started](https://docs.waveterm.dev/gettingstarted)
- [Wave configuration](https://docs.waveterm.dev/config), [customization](https://docs.waveterm.dev/customization), [backgrounds](https://docs.waveterm.dev/tab-backgrounds), [keybindings](https://docs.waveterm.dev/keybindings), [widgets](https://docs.waveterm.dev/widgets)
- [wsh reference](https://docs.waveterm.dev/wsh-reference), [Wave AI](https://docs.waveterm.dev/waveai), [telemetry](https://docs.waveterm.dev/telemetry)

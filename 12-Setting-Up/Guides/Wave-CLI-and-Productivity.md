# Wave CLI and safe productivity workflows

[Lesson](../12-The-Terminal-Emulator.md) · [All source commands](../Tools/12-WSH-Command-Reference.md)

## wsh architecture
CLI communicates with Wave's running app and block/connection context. Commands can open widgets, edit config, manage metadata and variables, initiate remote connections or run processes. It does not replace Bash/PowerShell. Installed-version help is authoritative; newer versions may add/remove commands. Block IDs identify widgets; --block selects a target when supported. Do not assume a remote command runs locally.

## Optional lab E — read-only discovery
Inside an existing Wave session:
```bash
wsh version
wsh help
wsh view --help
wsh setbg --help
wsh workspace --help
```
version identifies CLI; help lists actual operations; subcommand help reveals required arguments. No network or configuration changes. If command missing, stop rather than installing unknown utility.

## Optional lab F — fictional widget workflow
Use a scratch note and review local help for view, edit, term and notify. Open file preview and separate terminal block, inspect working directory before executing any command. run opens process in new block; example command depends on current CLI syntax; use installed help and benign echo only. deleteblock can close running work: save first and verify exact block. file, readfile, getmeta, getvar and workspace can access local or remote context; do not use on sensitive paths. setmeta/setvar/setconfig change state, not simple read operations. No command execution or widget changes claimed.

## Remote and AI boundaries
SSH uses verified server fingerprint and authorized identity; WSL selects existing distribution. Do not connect to unapproved hosts, add SSH keys or start/stop existing HTB VPN. Wave AI may consume terminal output and attached files/screenshots according to settings. Never send secrets, production evidence or private keys. Review model provider, context permissions, telemetry and possible charges before enabling. No AI service signup or API key needed. Avoid automatic execution of AI-suggested commands. Workspace variables are not assumed secure secret storage; dedicated current secret features have separate trust considerations.

## Review
Explain shell versus terminal, block versus tab, local versus remote execution, and why a GPU-rendered terminal does not speed up every application. Compare measured productivity, not aesthetics alone. All exercises unexecuted.
## References — reviewed December 13, 2026
- [Alacritty](https://alacritty.org/), [configuration](https://alacritty.org/config-alacritty.html)
- [Ghostty features](https://ghostty.org/docs/features), [installation](https://ghostty.org/docs/install/binary)
- [Wave download](https://www.waveterm.dev/download), [getting started](https://docs.waveterm.dev/gettingstarted)
- [Wave configuration](https://docs.waveterm.dev/config), [customization](https://docs.waveterm.dev/customization), [backgrounds](https://docs.waveterm.dev/tab-backgrounds), [keybindings](https://docs.waveterm.dev/keybindings), [widgets](https://docs.waveterm.dev/widgets)
- [wsh reference](https://docs.waveterm.dev/wsh-reference), [Wave AI](https://docs.waveterm.dev/waveai), [telemetry](https://docs.waveterm.dev/telemetry)

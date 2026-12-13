# Zsh — installation, startup and shell behavior

[Lesson](../13-The-Shell.md)

## Shell versus terminal
Terminal emulator renders I/O, Zsh parses and expands commands, launches programs and provides interactive editing. Shell options, arrays, globbing and startup rules differ from Bash; do not assume scripts are interchangeable. Keep script interpreter explicit.

## Conditional install
On an approved disposable Ubuntu/Debian environment:
```bash
command -v zsh
apt-cache policy zsh
apt-get -s install zsh
```

First checks command location, second package candidates, third simulates install. If needed and approved, sudo apt install zsh; review dependencies. zsh --version verifies actual release. zsh starts a nested shell; exit returns. No chsh needed. Source uses -y (automatic ordinary confirmation), not necessary.
First-user menu: q leaves configuration unchanged and can reappear, 0 writes minimal file, 1 shows menu, 2 uses administrator default if available. A prompt character alone cannot prove identity. Use whoami or id. $SHELL may still report Bash after zsh starts; ps -p $$ -o comm= shows current process name on Linux.

## Startup order
| File | Scope |
|---|---|
| .zshenv | Broad shell startup, including scripts; avoid output or interactive tasks |
| .zprofile | Login shell before interactive config |
| .zshrc | Interactive shell |
| .zlogin | Login shell after interactive config when applicable |
| .zlogout | Login-shell exit |
System counterparts may precede user files; ZDOTDIR or HOME determines user path. zsh -f skips ordinary startup config except unavoidable global zshenv behavior; not a sandbox.

## Optional lab A — inspect installed shell
```bash
command -v zsh
zsh --version
printf '%s\n' "$SHELL"
ps -p $$ -o comm=
```

Run only if installed; outputs vary. No system changes.
## Optional lab B — isolated interactive configuration
```bash
root=$(mktemp -d) || exit 1
printf '%s\n' "PROMPT='training%# '" 'HISTSIZE=0' 'SAVEHIST=0' > "$root/.zshrc"
zsh -n "$root/.zshrc"
ZDOTDIR="$root" zsh -i
```

Temporary directory avoids existing user startup files, though system startup scripts still run. -n checks syntax without executing file commands; -i starts interactive shell. Expected synthetic prompt; type exit to return. Inspect and remove only exact scratch file and directory if desired. Do not copy actual credentials. No execution claimed.
## Completion
Zsh completion system uses context and definitions to offer commands/arguments; compinit initializes it. In a plain isolated shell use autoload -Uz compinit then compinit -D to avoid writing a completion dump. Review insecure-directory warnings, do not bypass them. Oh My Zsh normally manages completion setup. Tab completion differs from history-based autosuggestion.
## Troubleshooting
Missing package: inspect supported distro/repository. Wrong startup file: check ZDOTDIR and whether interactive/login. Broken prompt: use known working Bash or zsh -f, restore reviewed backup. Do not change default shell until separate login tested. All examples unexecuted.
## Official references — reviewed December 13, 2026
- [Zsh startup files](https://zsh.sourceforge.io/Doc/Release/Files.html), [completion](https://zsh.sourceforge.io/Doc/Release/Completion-System.html), [new-user setup](https://zsh.sourceforge.io/Doc/Release/User-Contributions.html)
- [Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh), [installer](https://github.com/ohmyzsh/ohmyzsh/blob/master/tools/install.sh), [plugin overview](https://github.com/ohmyzsh/ohmyzsh/wiki/Plugins-Overview)
- [Autosuggestions installation](https://github.com/zsh-users/zsh-autosuggestions/blob/master/INSTALL.md), [syntax highlighting installation](https://github.com/zsh-users/zsh-syntax-highlighting/blob/master/INSTALL.md)
- [Powerlevel10k](https://github.com/romkatv/powerlevel10k), [font documentation](https://github.com/romkatv/powerlevel10k/blob/master/font.md)

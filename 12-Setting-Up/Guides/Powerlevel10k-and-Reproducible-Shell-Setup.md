# Powerlevel10k — prompt design and repeatable configuration

[Lesson](../13-The-Shell.md)

## Theme architecture
Powerlevel10k renders Zsh prompt, not terminal background. Segments can show current directory, Git state, last exit status, duration and runtime environment. Icons require compatible terminal font; configure font on client emulator even when shell runs remotely. Recommended MesloLGS NF font is optional, use official font documentation; no font files redistributed here. Upstream currently reports very limited support and no planned features; consider maintenance when adopting, not a promise of future fixes.

## Two installation paths — choose one
Source standalone route: clone --depth=1 into ~/powerlevel10k, source theme in .zshrc, restart. Repeated echo >> duplicates config; prefer one reviewed entry. If using Oh My Zsh, upstream documents:
```bash
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git "${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k"
```

Check existing destination and review revision first. In .zshrc before sourcing framework set ZSH_THEME="powerlevel10k/powerlevel10k". Do not also source standalone theme. --depth=1 limits history, not trust. Pin a reviewed revision for consistent builds. exec zsh replaces shell process; new terminal session is safer while testing. Wizard p10k configure writes configuration (normally ~/.p10k.zsh) and may update .zshrc; keep backup. Select readable font, prompt style, directory and Git info; avoid excessive segments. No actual theme installed.
## Optional lab E — original prompt without third-party dependencies
```bash
root=$(mktemp -d) || exit 1
printf '%s\n' "PROMPT='%F{green}%n@%m%f %F{cyan}%~%f %# '" 'HISTSIZE=0' 'SAVEHIST=0' > "$root/.zshrc"
zsh -n "$root/.zshrc"
ZDOTDIR="$root" zsh -i
```

%n user, %m host short name, %~ directory, %# privilege-dependent prompt character, %F color and %f reset. Prompt is display only. Type exit to return. No real config replaced. System startup still applies. No commands executed here.
## Optional lab F — reproducibility and startup benchmark plan
Record OS, Zsh version, framework/plugin/theme reviewed commit IDs, font and exact config template. Check dependencies and existing files; create timestamped backup with restrictive access, compare desired config rather than blindly append, validate syntax, test separate session and verify recovery. Keep dotfiles free of secrets. For installed Zsh compare repeated time zsh -fic exit and time zsh -ic exit in equivalent controlled context; -f skips ordinary user startup, -i requests interactive shell, -c executes exit. Startup scripts may have side effects; only test known reviewed configuration. Measurements vary by disk, cache, environment and prompts; no benchmark performed.
## Recovery
Keep Bash available, preserve original login shell. If prompt fails, use known working shell and restore verified config. Do not remove Zsh while it is account login shell. Do not delete unrelated history or configuration. Missing icons: set correct font in client emulator and re-run wizard only if desired. No changes to Windows, WSL, VPS or Docker.
## Official references — reviewed December 13, 2026
- [Zsh startup files](https://zsh.sourceforge.io/Doc/Release/Files.html), [completion](https://zsh.sourceforge.io/Doc/Release/Completion-System.html), [new-user setup](https://zsh.sourceforge.io/Doc/Release/User-Contributions.html)
- [Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh), [installer](https://github.com/ohmyzsh/ohmyzsh/blob/master/tools/install.sh), [plugin overview](https://github.com/ohmyzsh/ohmyzsh/wiki/Plugins-Overview)
- [Autosuggestions installation](https://github.com/zsh-users/zsh-autosuggestions/blob/master/INSTALL.md), [syntax highlighting installation](https://github.com/zsh-users/zsh-syntax-highlighting/blob/master/INSTALL.md)
- [Powerlevel10k](https://github.com/romkatv/powerlevel10k), [font documentation](https://github.com/romkatv/powerlevel10k/blob/master/font.md)

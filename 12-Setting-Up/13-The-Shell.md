# 13 — The Shell

Module 12 | Section 13/22 | December 13, 2026

[Module index](README.md) · [Zsh startup and completion](Guides/Zsh-Installation-and-Startup-Files.md) · [Oh My Zsh and plugins](Guides/Oh-My-Zsh-Plugins-and-Configuration.md) · [Powerlevel10k and reproducibility](Guides/Powerlevel10k-and-Reproducible-Shell-Setup.md) · [Commands](Tools/13-The-Shell-Commands.md) · [Visual atlas](Assets/13-The-Shell.svg) · [Offline tools](Assets/13-The-Shell-Interactive.html)

## Objectives
Understand Zsh as an interactive shell, Oh My Zsh as its configuration framework, two external plugins and Powerlevel10k as a prompt theme. Build a reproducible setup without losing existing configuration. Source has no explicit mandatory question or graded practical; XP not visible.

## Zsh installation and first launch
Source uses sudo apt install zsh -y then zsh. APT installs the package and dependencies, -y accepts ordinary prompts; review candidates first. zsh starts a child shell, does not permanently change account login shell. exit returns to parent. Check command -v zsh and zsh --version. New-user configuration may appear when startup files are absent: q exits without writing config, 0 creates minimal .zshrc, 1 opens menu, 2 selects administrator-provided configuration when offered. Exact menu depends on installation. Percent prompt is typical for an ordinary user but not proof of privilege.
ZDOTDIR selects user startup directory, default HOME. .zshenv runs broadly, .zprofile for login shells before .zshrc, .zshrc for interactive shells, .zlogin later for login shells, .zlogout during login-shell exit. Keep .zshenv minimal and quiet; put interactive themes/plugins in .zshrc. System startup paths vary. $SHELL usually describes login shell, not necessarily current process. chsh changes login shell for future sessions; not necessary here.

## Oh My Zsh
Source installer downloads remote code and executes it using sh -c with command substitution. It can clone framework, replace .zshrc after backing up and offer chsh/default shell changes. Do not blindly execute mutable remote code. Review official installer, use explicit options and separate configuration backups; --unattended avoids chsh and starting Zsh, --keep-zshrc preserves existing file. Neither makes an unreviewed installer trustworthy. Prefer reviewed pinned versions for repeatable deployments. No install on existing WSL required.

## Plugins
zsh-autosuggestions proposes text using history by default and can use completion; accepts suggestions through configured keybindings. It does not execute them automatically. zsh-syntax-highlighting colors the command buffer using shell context; visual status is not a security scan, syntax validation guarantee or authorization. Both run code in the interactive shell. Source clones both into custom/plugins beneath Oh My Zsh. Parameter expansion ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom} chooses default when variable unset or empty. Review repositories, versions, path ownership and existing folders. Add names once to existing plugins array before framework sourcing; syntax-highlighting should be last sourced, after other editing widgets. Do not overwrite unrelated plugin entries. Review history privacy and never put secrets in command arguments.

## Powerlevel10k
Prompt theme with context segments (directory, Git status, exit status, etc.). Source demonstrates standalone clone and source appended to .zshrc; a supported Oh My Zsh integration instead clones into custom/themes and sets ZSH_THEME="powerlevel10k/powerlevel10k" before framework source. Choose one route, not both; do not repeatedly append source. --depth=1 makes shallow clone, not a version pin. exec zsh replaces current shell process and reloads startup files; save work first. p10k configure opens wizard and writes ~/.p10k.zsh by default; check existing config and font support (MesloLGS NF recommended, set in actual terminal emulator). Upstream README currently states support is very limited and new features are not planned. Existing theme remains useful for learning; do not promise ongoing fixes.
Prompt appearance is not privilege or server identity proof. Verify with whoami, pwd, hostname when needed. Plugin and theme startup cost varies; compare measurements rather than assuming all plugins are slow.

## Reproducibility and recovery
Track reviewed nonsecret templates and dependency versions, use conditional directory checks, validate syntax with zsh -n FILE, test isolated ZDOTDIR and a separate session, preserve working Bash/default login shell, avoid duplicate appends and blindly copying dotfiles. Syntax check does not prove runtime safety. No private history, keys, tokens, .env or personal paths in Git. Never run framework as root unnecessarily.
## Status
No software installed, shell changed, framework/plugin cloned onto learner host, font installed or configuration modified. Supplemental examples unexecuted. Prior Section 11 question acceptance unverified. Next actual Section 14/22.
## Official references — reviewed December 13, 2026
- [Zsh startup files](https://zsh.sourceforge.io/Doc/Release/Files.html), [completion](https://zsh.sourceforge.io/Doc/Release/Completion-System.html), [new-user setup](https://zsh.sourceforge.io/Doc/Release/User-Contributions.html)
- [Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh), [installer](https://github.com/ohmyzsh/ohmyzsh/blob/master/tools/install.sh), [plugin overview](https://github.com/ohmyzsh/ohmyzsh/wiki/Plugins-Overview)
- [Autosuggestions installation](https://github.com/zsh-users/zsh-autosuggestions/blob/master/INSTALL.md), [syntax highlighting installation](https://github.com/zsh-users/zsh-syntax-highlighting/blob/master/INSTALL.md)
- [Powerlevel10k](https://github.com/romkatv/powerlevel10k), [font documentation](https://github.com/romkatv/powerlevel10k/blob/master/font.md)

# Section 13 — Shell command reference

[Lesson](../13-The-Shell.md)

| Command or token | Meaning |
|---|---|
| sudo apt install zsh -y | Install Zsh; -y accepts ordinary prompts; review dependencies first |
| command -v zsh | Locate installed shell |
| zsh --version | Show version |
| zsh | Start child Zsh shell |
| exit | Leave current shell |
| q / 0 / 1 / 2 | Source first-user menu: quit without changes / minimal file / menu / administrator template |
| chsh -s PATH | Change account login shell; not required for testing |
| sh -c | Execute supplied string as shell code |
| curl -fsSL URL | Fetch URL, fail on HTTP errors, quiet progress, show errors, follow redirects |
| $(...) | Command substitution |
| --unattended | Oh My Zsh installer option; skip login-shell change and auto-start |
| --keep-zshrc | Preserve existing Zsh config during framework installation |
| git clone URL PATH | Clone repository to a new destination; review and pin revision |
| ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom} | Use custom directory variable or default when unset/empty |
| plugins=(...) | Zsh array of framework plugins; merge existing entries |
| source FILE | Execute file in current shell context |
| ZSH_THEME | Oh My Zsh theme selection |
| git clone --depth=1 URL PATH | Shallow clone; not version pinning |
| echo 'source ...' >> FILE | Append text to config; repeat can duplicate entries |
| exec zsh | Replace current shell process with Zsh |
| p10k configure | Run Powerlevel10k configuration wizard |
| ~/.p10k.zsh | Default generated theme settings |
| zsh -n FILE | Parse for syntax errors without normal execution; not security validation |
| zsh -f | Skip ordinary startup files; global zshenv still applies |
| ZDOTDIR=PATH zsh -i | Start interactive shell with alternate user startup directory |
| ps -p $$ -o comm= | Inspect current shell process name on Linux |
| autoload -Uz compinit | Register completion initialization function |
| compinit -D | Initialize completion without dump file |
| time zsh -ic exit | Measure startup of known reviewed interactive configuration |

All source commands explained; no installations or changes performed. Never run unreviewed downloaded scripts, expose history secrets or overwrite working dotfiles. [Zsh docs](https://zsh.sourceforge.io/Doc/Release/) · [Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh) · [Powerlevel10k](https://github.com/romkatv/powerlevel10k).

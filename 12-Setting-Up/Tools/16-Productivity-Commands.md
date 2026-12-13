# Section 16 — Productivity command reference

[Lesson](../16-Productivity-Utilities.md)

| Command | Purpose / caution |
|---|---|
| apt-cache policy fzf eza bat btop | Inspect available and installed package versions |
| apt-get -s install fzf eza bat btop | Simulate installation, no package changes |
| sudo apt install fzf | Install repository version after approval |
| git clone --depth 1 URL ~/.fzf | Shallow clone reviewed repository into unused destination |
| ~/.fzf/install | Execute reviewed FZF installer; may download binary and edit startup files |
| fzf --version / fzf --help | Check installed features |
| fzf --style full | Decorated interface, requires compatible version |
| fzf --preview 'head -n 40 -- {}' | Preview selected known text file |
| --bind 'focus:transform-header:file --brief {}' | Run type identification on focus change, version-dependent |
| find . -type f | Enumerate regular files beneath current directory |
| find . -type f -print0 | NUL-separated path records |
| fzf --read0 --print0 | NUL-separated input/output for compatible consumers |
| vim ~/.zshrc | Review/edit Zsh interactive config; preserve backup |
| source ~/.zshrc | Execute config within current Zsh |
| sudo apt install eza | Install enhanced listing tool |
| eza --all --header --long | Show hidden entries and long metadata |
| eza --git-ignore | Hide ignored files if supported |
| eza --long --sort=modified | Sort by modification time |
| eza --tree --level=2 | Show bounded directory hierarchy |
| eza -lbhHigUmuSa | Source compact metadata options; see Eza guide for each flag |
| eza -lbhHigUmuSa@ | Add extended attributes |
| alias htbls='eza --all --long --header' | Temporary interactive alias |
| unalias htbls | Remove that exact alias |
| command ls | Invoke command without interactive ls alias |
| sudo apt install bat | Install viewer; executable may be batcat |
| command -v batcat / command -v bat | Resolve actual installed executable |
| batcat FILE | View text with highlighting and decorations |
| batcat --plain --paging=never FILE | View plain text without pager |
| batcat --line-range=:40 FILE | View first 40 lines |
| batcat --list-themes | Inventory installed themes |
| sudo apt install btop | Install resource monitor |
| btop --version / btop --help | Inspect installed features |
| btop | Start monitoring dashboard; q normally quits |
| free -h | Linux memory summary |
| df -h . | Filesystem capacity for current path |
| uptime | Uptime and load averages |

Source installation commands with -y automatically accept ordinary confirmation prompts; review dependencies first. All examples unexecuted. No existing aliases or binaries replaced. Keep standard find, ls, cat and top for compatibility. [FZF](https://github.com/junegunn/fzf) · [Eza manual](https://github.com/eza-community/eza/blob/main/man/eza.1.md) · [Bat](https://github.com/sharkdp/bat) · [Btop](https://github.com/aristocratos/btop)

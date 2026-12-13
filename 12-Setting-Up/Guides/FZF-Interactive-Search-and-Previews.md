# FZF — interactive filtering and previews

[Lesson](../16-Productivity-Utilities.md)

## Mechanism
Fuzzy matching ranks candidates by character matches and scoring. It works on arbitrary lists, not just file paths. find traverses directories and evaluates predicates; grep searches text; fzf filters candidate records interactively. Press Enter to select, Esc to cancel. Never automatically execute selected text as a command.

## Install choices
Inspect command -v fzf, fzf --version, apt-cache policy fzf and apt-get -s install fzf. If needed and approved, sudo apt install fzf. Ubuntu Noble package is 0.44.1, whereas source displays 0.61.3; --style full arrived in 0.58. Use version-compatible commands. Source alternative:
```bash
git clone --depth 1 https://github.com/junegunn/fzf.git ~/.fzf
~/.fzf/install
```
--depth 1 is shallow history, not pinned revision; check unused target and review actual installer before execution. It can download a binary and configure fuzzy completion and keybindings. Source accepts changes to .bashrc and .zshrc, adding conditional source of .fzf.bash/.fzf.zsh. Preserve backups, choose deliberately, and use installer uninstall procedure only for this installation. Current integrations vary by version. source ~/.zshrc executes configuration in current Zsh; not appropriate in Bash.

## Source alias analysis
```zsh
alias ff="fzf --style full --preview 'fzf-preview.sh {}' --bind 'focus:transform-header:file --brief {}'"
```
ff is an arbitrary alias name. --style full selects decorated interface; --preview specifies a shell command run for selection; {} is substituted by fzf with shell-quoted current record; focus event triggers transform-header, whose command emits header text; file --brief omits filename in type description. Requires supported fzf version, actual fzf-preview.sh on PATH and its dependencies. Check command -v fzf-preview.sh and command -v file. Avoid running unknown preview scripts or browsing credentials. Do not assume previews are read-only if customized.

## Optional lab A — synthetic candidate list
```bash
printf '%s\n' 'report.txt' 'network-notes.md' 'python-demo.py' | fzf
```
Type ntmd for network-notes.md, if matching scorer returns it; select Enter or cancel Esc. Output is selected string, not executed. No actual files required. No test performed.

## Optional lab B — scratch file preview
```bash
root=$(mktemp -d) || exit 1
printf '%s\n' 'Synthetic report' > "$root/report.txt"
printf '%s\n' 'Synthetic notes' > "$root/notes.txt"
(
  cd "$root" || exit 1
  find . -type f | fzf --preview 'head -n 40 -- {}'
)
```
find . starts here, -type f selects regular files; pipe sends list to fzf; head -n 40 displays first 40 lines; -- ends options. Known simple filenames only. For arbitrary paths with newline characters use NUL-safe find -print0 and fzf --read0 --print0 with a compatible consumer. Do not pipe output into sh or eval. To preview synthetic files with Bat, substitute batcat --color=always --paging=never --line-range=:40 -- {} if installed (bat on other systems). Eza can preview known directories, not file contents. No runtime test.

## Troubleshooting
Unknown --style: inspect version, omit optional style or use reviewed compatible release. Preview helper missing: use a known local text viewer. Empty input: inspect candidate generator and current directory; do not search whole system indiscriminately. Missing keybindings: inspect shell-specific official integration. Do not overwrite startup files. 
## References — reviewed December 13, 2026
- [FZF upstream](https://github.com/junegunn/fzf), [0.58 style feature](https://junegunn.github.io/fzf/releases/0.58.0/), [preview helper](https://github.com/junegunn/fzf/blob/master/bin/fzf-preview.sh)
- [Ubuntu Noble FZF](https://packages.ubuntu.com/noble/fzf), [Ubuntu utilities](https://packages.ubuntu.com/noble/utils/)
- [Eza manual](https://github.com/eza-community/eza/blob/main/man/eza.1.md), [Ubuntu Eza manual](https://manpages.ubuntu.com/manpages/noble/man1/eza.1.html), [Eza colors](https://github.com/eza-community/eza/blob/main/man/eza_colors.5.md)
- [Bat](https://github.com/sharkdp/bat), [Btop](https://github.com/aristocratos/btop)

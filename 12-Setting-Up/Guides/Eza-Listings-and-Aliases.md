# Eza — directory listings and all source aliases

[Lesson](../16-Productivity-Utilities.md)

Install only if needed: apt-cache policy eza; apt-get -s install eza; sudo apt install eza after review. Source adds -y to auto-confirm. Verify eza --version and man eza. Ubuntu Noble provides Eza; exact installed options depend on version/build.

## Source aliases (as supplied)
```zsh
alias ls='eza $eza_params'
alias l='eza --git-ignore $eza_params'
alias ll='eza --all --header --long $eza_params'
alias llm='eza --all --header --long --sort=modified $eza_params'
alias la='eza -lbhHigUmuSa'
alias lx='eza -lbhHigUmuSa@'
alias lt='eza --tree $eza_params'
alias tree='eza --tree $eza_params'
```
ls basic enhanced listing; l excludes Git-ignored entries; ll shows long all with headings; llm sorts by modification time (not necessarily newest first); la detailed metadata; lx adds extended attributes; lt and tree show hierarchy. eza_params is undefined in source. In Zsh scalar expansion does not split like Bash by default. Use explicit flags or a proper array expanded as "${eza_params[@]}" in Zsh. Avoid overriding ls/tree initially; aliases are interactive conveniences, not full substitutes.

## Every compact flag
| Flag | Meaning |
|---|---|
| -l | Long view |
| -b | Binary size prefixes |
| -h | Column headings |
| -H | Hard link count |
| -i | Inode number |
| -g | Group |
| -U | Created timestamp |
| -m | Modified timestamp |
| -u | Accessed timestamp |
| -S | Allocated filesystem block size |
| -a | Hidden entries |
| -@ | Extended attributes and sizes |
Multiple time flags can be interpreted differently across versions; inspect installed help and prefer explicit --time=modified for unambiguous single timestamp. Creation timestamp and attributes depend on filesystem. --git requires Git support in build; statuses reflect index/worktree, not security. --icons may require a compatible client font, --hyperlink depends on terminal support. --git-ignore can hide important ignored files from listing, not secure them.

## Optional lab C — synthetic metadata
```bash
root=$(mktemp -d) || exit 1
mkdir "$root/docs"
printf '%s\n' 'Training' > "$root/docs/note.txt"
printf '%s\n' 'Synthetic hidden file' > "$root/.sample"
eza --all --header --long "$root"
eza --tree --level=2 --all "$root"
eza --long --sort=modified "$root"
```
Expected hidden .sample visible, docs directory and note in tree, actual metadata varies. Tree depth limits output. No execution.
## Optional lab D — safe alias test
In current disposable Zsh session only:
```zsh
alias htbls='eza --all --long --header'
alias htbtree='eza --tree --level=2'
```
Use only scratch directory. unalias htbls htbtree removes these temporary aliases. To persist, review existing ~/.zshrc backup and avoid duplicate definitions, then test separate shell. Use command ls for traditional behavior when alias exists. No edits performed.
## Themes
EZA_COLORS/LS_COLORS and supported theme.yml configure colors; consult installed docs. Icons and colors assist readability, not proof of permission or safety. Do not parse human-oriented output for automation. 
## References — reviewed December 13, 2026
- [FZF upstream](https://github.com/junegunn/fzf), [0.58 style feature](https://junegunn.github.io/fzf/releases/0.58.0/), [preview helper](https://github.com/junegunn/fzf/blob/master/bin/fzf-preview.sh)
- [Ubuntu Noble FZF](https://packages.ubuntu.com/noble/fzf), [Ubuntu utilities](https://packages.ubuntu.com/noble/utils/)
- [Eza manual](https://github.com/eza-community/eza/blob/main/man/eza.1.md), [Ubuntu Eza manual](https://manpages.ubuntu.com/manpages/noble/man1/eza.1.html), [Eza colors](https://github.com/eza-community/eza/blob/main/man/eza_colors.5.md)
- [Bat](https://github.com/sharkdp/bat), [Btop](https://github.com/aristocratos/btop)

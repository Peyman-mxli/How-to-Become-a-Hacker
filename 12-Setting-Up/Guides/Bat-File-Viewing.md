# Bat — text viewing and Git indicators

[Lesson](../16-Productivity-Utilities.md)

Bat highlights recognized syntax, displays line numbers, can page output and show changes in tracked files. Traditional cat concatenates byte streams; preserve it for scripts and raw data. On some Debian/Ubuntu releases the package bat provides executable batcat due to historical name conflict.

## Install and verify
apt-cache policy bat; apt-get -s install bat; sudo apt install bat only if needed and approved. Check command -v batcat and command -v bat; run corresponding --version. Do not overwrite /usr/bin/cat or create system-wide aliases.

## Optional lab E — compare text viewers
```bash
root=$(mktemp -d) || exit 1
printf '%s\n' 'def add(a, b):' '    return a + b' 'print(add(2, 3))' > "$root/demo.py"
cat "$root/demo.py"
batcat "$root/demo.py"
batcat --plain --paging=never "$root/demo.py"
batcat --line-range=:2 "$root/demo.py"
```
Use bat instead if actual executable name is bat. Expected same source text with decorations in interactive view; --plain disables decorations, --paging=never avoids pager, --line-range=:2 displays initial two lines. --color=always forces color for compatible preview; don't use in plain logs. --language=python selects syntax explicitly; --list-themes inventories themes; --theme NAME selects available theme. No code executed from file. q exits common less pager; actual pager may differ. Never view credentials or unknown binary files simply for preview.
## Optional lab F — Git marker concept
In a fresh synthetic Git repo, track a scratch text file, commit using local fictional identity, then edit one line. Compare git diff and bat output. Markers indicate differences relative to supported Git baseline; exact styling depends on build/version and repository state. Git diff is authoritative for review. No repo or file changes performed.
## Aliases and recovery
Use alias bview='batcat --paging=never' in disposable shell, instead of redefining cat globally. unalias bview removes it. If output seems missing, check pager, file path, syntax and actual installed name. Avoid setting pager to Bat itself. No runtime tests.
## References — reviewed December 13, 2026
- [FZF upstream](https://github.com/junegunn/fzf), [0.58 style feature](https://junegunn.github.io/fzf/releases/0.58.0/), [preview helper](https://github.com/junegunn/fzf/blob/master/bin/fzf-preview.sh)
- [Ubuntu Noble FZF](https://packages.ubuntu.com/noble/fzf), [Ubuntu utilities](https://packages.ubuntu.com/noble/utils/)
- [Eza manual](https://github.com/eza-community/eza/blob/main/man/eza.1.md), [Ubuntu Eza manual](https://manpages.ubuntu.com/manpages/noble/man1/eza.1.html), [Eza colors](https://github.com/eza-community/eza/blob/main/man/eza_colors.5.md)
- [Bat](https://github.com/sharkdp/bat), [Btop](https://github.com/aristocratos/btop)

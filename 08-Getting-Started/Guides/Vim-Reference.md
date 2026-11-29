# Vim reference

[Lesson](../06-Basic-Tools.md)

Vim (Vi Improved) keyboard-driven modal editor; plugins and extensions possible. Normal mode is NOT read-only, editing commands modify buffer. Insert i types text, Visual v selects, command-line : accepts commands; Esc returns to Normal (or cancels command). Source vim /etc/hosts opens system hostname mapping file; do not alter system config for practice. Safe example new unique disposable file:
```bash
vim "$HOME/vim-practice.txt"
```
Choose filename not containing important data. i -> type -> Esc -> :wq saves/quits. Normal keys:
| Command | Meaning |
| --- | --- |
| `h/j/k/l` | Left/down/up/right |
| `x` | Delete character |
| `dw` | Delete through word motion |
| `dd` | Delete current line |
| `yw` | Yank through word motion |
| `yy` | Yank current line |
| `p` | Put after cursor or below line |
| `u` | Undo |
| `Ctrl+R` | Redo |
| `gg` | First line |
| `G` | Last line |
| `/text` | Search forward |
| `4yw` | Yank four word motions |
| `3dd` | Delete three lines |
| `2yy` | Yank two lines |
| `5j` | Move down five lines |
Delete normally places text in register; yank copies. Counts repeat many motions/operators. Colon commands:
| Command | Purpose |
| --- | --- |
| `:1` | Line 1 |
| `:w` | Save |
| `:q` | Quit if no unsaved changes |
| `:q!` | Discard unsaved changes and quit |
| `:wq` | Write and quit |
| `:set number` | Show line numbers |
| `:help` | Help |
:q! discards unsaved edits; do not use accidentally. :w may fail permissions; practice own writable file, don't elevate blindly. If stuck press Esc, then choose appropriate save/quit command. Built-in vimtutor if installed; command -v vim and vim --version check. Official https://www.vim.org/download.php and https://vimhelp.org/index.txt.html . [Offline mode simulator](../Assets/06-Basic-Tools-Interactive.html) stores only example memory, not actual file. Use VS Code for bigger projects, Vim for approved terminal edits. No install or file modified.

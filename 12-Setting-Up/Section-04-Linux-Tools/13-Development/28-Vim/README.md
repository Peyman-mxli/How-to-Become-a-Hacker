# Vim (Vi Improved) — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A modal text editor for editing code, notes and configuration. Normal mode interprets keystrokes as commands, Insert mode enters text, Visual mode selects text and command-line mode accepts colon commands.

## Internal operation
The editor maintains a buffer in memory and writes it to a file when requested. Changes to a buffer do not automatically alter the source file until saved. Swap files can help recover unsaved edits.

## Individual installation
On an owned Debian-family training system only, inspect candidate, simulate, and install if needed:
```bash
apt-cache policy vim
apt-get -s install vim
sudo apt install vim
vim --version
```
policy reads metadata; -s simulates; sudo elevates for changes; final command checks installed version. Stop on unwanted changes; never mix distro repositories. No installation executed.

## Practical example
```bash
root=$(mktemp -d)
vim "$root/note.txt"
```
Enter i (Insert), type Training note, press Esc (Normal), type :wq and Enter (write and quit). Then cat "$root/note.txt" should display the synthetic note. :q! discards unsaved changes; use only intentionally. No root or production config. Inspect and delete exact scratch file and empty folder when finished.

## Troubleshooting
If stuck, press Esc once and inspect mode; if no write permission, use owned path instead of sudo. Do not edit system configuration to learn modes. A terminal without proper TERM may affect rendering.

## Review
Explain the tool's underlying model, what the commands change and how to verify completion. Record actual output only after execution. All expected results are illustrative.

## References
- [Project documentation](https://www.vim.org/docs.php)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

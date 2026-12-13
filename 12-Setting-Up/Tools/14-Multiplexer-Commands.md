# Section 14 — Multiplexer command and shortcut reference

[Lesson](../14-The-Multiplexer.md) · [Full configuration analysis](../Guides/Tmux-Configuration-and-Status-Bar.md)

| Command | Purpose |
|---|---|
| sudo snap install ghostty --classic | Install reviewed Snap on suitable GUI host; broad confinement |
| cd ~/.config/ghostty | Enter actual config directory if present |
| mkdir -p themes | Create themes folder if absent |
| vim themes/TrainingNight | Edit unique new theme inside correct folder |
| ghostty +list-themes | List available themes |
| ghostty +show-config --default --docs | Inspect documented default options |
| sudo apt install tmux | Install after reviewing package candidates |
| tmux -V | Print version |
| tmux | Start/attach new session as appropriate |
| tmux new-session -s NAME | Create named session |
| tmux ls | List sessions |
| tmux attach -t NAME | Attach to existing named session |
| tmux detach-client | Detach client, leaving session |
| tmux list-windows | List windows |
| tmux list-panes | List panes |
| tmux split-window -v | Top/bottom split |
| tmux split-window -h | Left/right split |
| tmux source-file ~/.tmux.conf | Reload reviewed configuration; can execute scripts |
| tmux -S SOCKET -f CONFIG new-session -s NAME | Separate server with private socket and explicit config |
| tmux kill-session -t NAME | End exact target session and processes; only disposable target after review |
| git clone URL PATH | Clone reviewed plugin repository |
| tree -d ~/.tmux | List directory tree only (tree package required) |
| infocmp tmux-256color | Inspect terminfo entry |
| tmux show-options -g | View global options |

## Default and source shortcuts
| Action | Default prefix Ctrl+b | Source prefix Ctrl+Space |
|---|---|---|
| Detach | d | d |
| Split top/bottom | " | x |
| Split left/right | % | y |
| Move pane | arrows | h/j/k/l or unchanged arrow bindings |
| Create window | c | W prompts for name, c retained unless rebound |
| Rename window | , | t prompts, comma retained unless rebound |
| Zoom pane | z | z |
| Select window | w or numeric | w or numeric (if exists) |
| List sessions | s | s |
| Reload | source-file command | r |
| Install TPM plugins | I after TPM loaded | I after TPM loaded |

Keys are sequential: press prefix, release, then command key. I is capital i. Source x overrides default kill-pane binding; check active configuration with tmux list-keys. No commands executed on learner system. Refer to [tmux manual](https://man.openbsd.org/tmux), [TPM](https://github.com/tmux-plugins/tpm) and [Ghostty docs](https://ghostty.org/docs/config).

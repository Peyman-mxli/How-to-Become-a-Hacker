# Tmux reference

[Lesson](../06-Basic-Tools.md)

Tmux server manages sessions, client attaches, session contains windows, window contains panes. Check command -v tmux; tmux -V reports version. Source sudo apt install tmux -y: sudo elevates, apt package manager, install package, -y confirms automatically; prefer reviewing changes before confirmation. No install today.
```bash
tmux
tmux new -s htb-study
tmux ls
tmux attach -t htb-study
```
tmux starts client/session, new creates session, -s name, ls lists sessions, attach connects, -t target. Use either unnamed or named start as needed; avoid nested sessions accidentally. Default prefix Ctrl+B, release then command:
| Key | Action |
| --- | --- |
| `c` | New window |
| `0 or 1` | Select numbered window |
| `%` | Left/right panes |
| `"` | Top/bottom panes |
| `Arrow keys` | Select adjacent pane |
| `n` | Next window |
| `p` | Previous window |
| `z` | Toggle pane zoom |
| `d` | Detach |
| `[` | Copy mode |
| `?` | Key bindings |
Detach retains server-side session while server alive, not guaranteed after reboot/WSL shutdown. Ctrl+B then % makes left/right, double quote top/bottom. Arrow keys select. Example three panes commands/notes/logs. From intended pane:
```bash
tmux capture-pane -p > pane-output.txt
```
capture-pane captures pane, -p stdout, > overwrites named file. Default visible pane region, not necessarily all history. Review private logs before publication. Do not capture credentials. If prefix differs, Ctrl+B ? displays keys when default active; consult config ~/.tmux.conf and official docs. If no session, tmux ls verifies. Official https://github.com/tmux/tmux/wiki/Getting-Started ; [IppSec channel](https://www.youtube.com/@ippsec) for supplementary learning (exact video URL not supplied). [Offline simulator](../Assets/06-Basic-Tools-Interactive.html). For development panes separate Flask server, local API and notes; no execution.

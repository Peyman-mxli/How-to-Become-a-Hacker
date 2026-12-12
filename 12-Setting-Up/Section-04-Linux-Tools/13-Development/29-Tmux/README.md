# tmux — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A terminal multiplexer that manages sessions, windows and panes. It allows a shell session to continue while the terminal client detaches. It is not a network connection or automatic audit logger.

## Internal operation
A tmux server manages pseudo-terminals; a client attaches to a named session. Windows group panes, each running a shell/program. Detach leaves processes running; exit ends the shell.

## Individual installation
On an owned Debian-family training system only, inspect candidate, simulate, and install if needed:
```bash
apt-cache policy tmux
apt-get -s install tmux
sudo apt install tmux
tmux -V
```
policy reads metadata; -s simulates; sudo elevates for changes; final command checks installed version. Stop on unwanted changes; never mix distro repositories. No installation executed.

## Practical example
```bash
tmux new-session -s setup-training
```
Use a unique session name not already in tmux ls. Inside, run echo 'Training pane'. Press Ctrl+B then % to split vertically; Ctrl+B then arrow moves pane; Ctrl+B then d detaches. Outside, tmux ls lists sessions; tmux attach -t setup-training reattaches. Exit both training panes normally. Expected session absent afterward; tmux ls may report no server when none remain. Do not kill other sessions.

## Troubleshooting
If nesting tmux, use separate terminal or inspect key prefix; default Ctrl+B can be customized. Detach is not exit. Avoid storing sensitive output in logs; tmux does not automatically log every action.

## Review
Explain the tool's underlying model, what the commands change and how to verify completion. Record actual output only after execution. All expected results are illustrative.

## References
- [Project documentation](https://github.com/tmux/tmux/wiki/Getting-Started)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

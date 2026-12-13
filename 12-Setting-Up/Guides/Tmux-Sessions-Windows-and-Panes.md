# Tmux — sessions, windows, panes and remote continuity

[Lesson](../14-The-Multiplexer.md)

## Architecture
A server manages PTYs, processes and sessions; clients display and send input. A session groups windows; each window contains panes; each pane has its own shell/process and scrollback. Sessions can share windows and clients; use only your own account/socket unless explicitly authorized. A remote SSH connection carries terminal I/O, not the persistent session itself. Start tmux on the remote host (after authorized SSH), then reconnect to the same surviving remote host and account. Starting tmux locally cannot preserve a disconnected remote SSH process by itself.

## Install or inspect
```bash
command -v tmux
tmux -V
apt-cache policy tmux
apt-get -s install tmux
```

Check availability, version, candidate and simulation. If approved and missing on a Debian-family system, sudo apt install tmux; source -y auto-accepts ordinary prompts. No new VM or paid VPS needed. WSL is sufficient for optional learning; shutdown or termination can end sessions.

## Optional lab A — local session and detachment
On an existing Linux shell outside tmux with tmux installed:
```bash
tmux new-session -s training14
```

Run a harmless command such as pwd in the new session. Ctrl+b then d detaches using defaults. In parent shell:
```bash
tmux list-sessions
tmux attach-session -t training14
```

-s names session, -t chooses target. Expected surviving session with scrollback; actual output varies. Choose a unique name and never terminate a pre-existing session. Type exit in the sole training pane to finish (or kill-session -t training14 only after confirming target is the disposable session). Do not use kill-server on normal server. No execution claimed.

## Optional lab B — layout with default bindings
Prefix Ctrl+b, then c new window, n/p next/previous, w choose window, s choose session, comma rename window, percent left/right split, double quote top/bottom split, arrow move pane, o cycle panes, z zoom/unzoom, d detach. x closes selected pane after confirmation; avoid if work unsaved. Source custom prefix and x/y replace default meaning. -h splits left/right, -v top/bottom. On shared socket a client may see or modify other work. No actual layout created.

## Optional lab C — isolated config server
Use a unique private scratch directory and socket label; do not change existing ~/.tmux.conf:
```bash
root=$(mktemp -d) || exit 1
cat > "$root/tmux.conf" <<'EOF'
set -g prefix C-space
set -g mouse on
set -g history-limit 2000
set -g base-index 1
setw -g pane-base-index 1
bind x split-window -v
bind y split-window -h
bind h select-pane -L
bind j select-pane -D
bind k select-pane -U
bind l select-pane -R
EOF
tmux -S "$root/socket" -f "$root/tmux.conf" new-session -s training14
```

-S specifies dedicated socket path; -f selects configuration for fresh server. Test Ctrl+Space then x/y and navigation; Ctrl+Space then d detaches. Reattach with tmux -S "$root/socket" attach -t training14. Keep scratch path until done. After confirming only training work, close panes or kill that exact session on that socket; no global cleanup. No remote host or learner environment changed.

## Troubleshooting
No server running: inspect same host/user/socket; do not assume session restored. Nested tmux: prefix forwarding depends on bindings; use separate terminal for test. Ctrl+Space captured by terminal/input method: keep default or choose another reviewed prefix. Garbled colors: check TERM/terminfo and emulator capabilities. Session vanished after WSL shutdown or VPS restart: expected possible loss; save files independently. No runtime tests.
## References (reviewed December 13, 2026)
- [tmux Getting Started](https://github.com/tmux/tmux/wiki/Getting-Started), [manual](https://man.openbsd.org/tmux)
- [Ghostty configuration](https://ghostty.org/docs/config), [themes](https://ghostty.org/docs/features/theme), [options](https://ghostty.org/docs/config/reference), [Snap package](https://snapcraft.io/ghostty)
- [TPM](https://github.com/tmux-plugins/tpm), [plugin paths](https://github.com/tmux-plugins/tpm/blob/master/docs/changing_plugins_install_dir.md)
- [Catppuccin](https://github.com/catppuccin/tmux), [status line](https://github.com/catppuccin/tmux/blob/main/docs/reference/status-line.md)

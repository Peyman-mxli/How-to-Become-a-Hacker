# Btop — terminal resource monitoring

[Lesson](../16-Productivity-Utilities.md)

Btop presents sampled system metrics in a terminal UI. Source compares it with top and htop; each remains useful. Install only when needed: apt-cache policy btop; apt-get -s install btop; sudo apt install btop (source -y auto-confirms). Check btop --version and btop --help; start btop as ordinary user, q exits normally. Do not elevate to see more sensors or terminate processes.

## Metrics
| Panel | Meaning |
|---|---|
| CPU | Utilization over sample interval, per-core activity; load average is not identical to percentage |
| Memory | RAM used/available, cache and swap where available; cached memory can be reclaimable |
| Disk | Filesystem capacity and read/write throughput when exposed |
| Network | Interface receive/transmit rates and totals |
| Processes | PID, command, CPU and memory utilization; sort/filter to investigate |
CPU above 100% for a process may reflect multiple cores depending on normalization. Disk space and disk I/O differ. Network speed and total transfer differ. One sample cannot prove a performance issue. GPU and temperature depend on platform and drivers. WSL shows Linux guest/cgroup-visible resources, not full Windows host telemetry; use Windows Task Manager for host context.

## Optional lab G — read-only observation
If already installed, start btop, observe idle metrics for several samples and compare with ordinary existing workload (no synthetic stress). Inspect process names without sending signals. q to exit. Compare free -h, df -h ., uptime and ps -eo comm,%cpu,%mem --sort=-%cpu | head -n 8; these provide different sampling/aggregation. Output depends on host. Do not publish sensitive process names or paths.
## Optional lab H — diagnose fictional metrics
Case: CPU low, disk nearly full, memory available. Investigate storage capacity and application logs before assuming CPU bottleneck. Case: CPU high briefly during build, then normal. Compare baseline, duration and application latency before action. Avoid stopping services or removing files based solely on a dashboard.
## Configuration
Btop supports themes and interactive options; typical Linux config is under XDG_CONFIG_HOME/btop or ~/.config/btop. Check installed version and path. Backup before editing; prefer menu options. No config, processes or actual performance changed; no benchmark.
## References — reviewed December 13, 2026
- [FZF upstream](https://github.com/junegunn/fzf), [0.58 style feature](https://junegunn.github.io/fzf/releases/0.58.0/), [preview helper](https://github.com/junegunn/fzf/blob/master/bin/fzf-preview.sh)
- [Ubuntu Noble FZF](https://packages.ubuntu.com/noble/fzf), [Ubuntu utilities](https://packages.ubuntu.com/noble/utils/)
- [Eza manual](https://github.com/eza-community/eza/blob/main/man/eza.1.md), [Ubuntu Eza manual](https://manpages.ubuntu.com/manpages/noble/man1/eza.1.html), [Eza colors](https://github.com/eza-community/eza/blob/main/man/eza_colors.5.md)
- [Bat](https://github.com/sharkdp/bat), [Btop](https://github.com/aristocratos/btop)

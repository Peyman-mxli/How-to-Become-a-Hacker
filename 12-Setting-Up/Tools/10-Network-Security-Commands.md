# Section 10 — Network security command reference

[Lesson](../10-Network-Security.md)

| Command / token | Meaning and caveat |
|---|---|
| curl -fsSL URL | Download with HTTP failure detection, quiet progress, error display, redirects |
| pipe to sh | Immediately execute downloaded shell text; review official installation instead |
| netbird up | Start/connect client according to current profile; changes networking |
| --setup-key | Enrollment credential argument; avoid exposing secret in history/process arguments |
| --setup-key-file PATH | Current CLI option for protected runtime secret file |
| netbird version / status | Inspect installed version and connection state |
| ip addr show wt0 | Inspect actual overlay interface addresses |
| ifconfig wt0 | Legacy net-tools interface query |
| ip -s link show wt0 | Interface counters and state |
| ip -br addr | Brief interface inventory |
| ip route show | IPv4 route inventory |
| ssh USER@HOST | Authorized SSH connection; verify fingerprint and configured port |
| ufw --force reset | Deletes existing UFW rules and resets firewall; not run |
| ufw allow in on wt0 | Broad inbound interface rule; not recommended as blanket trust |
| ufw default deny incoming | Default unmatched inbound policy |
| ufw default allow outgoing | Default unmatched outbound policy |
| ufw --force enable | Enable firewall without interactive warning; not run |
| sudo ufw status verbose | Inspect UFW rules/defaults, not complete effective firewall |
| sudo ufw status numbered | Inspect numbered rules |
| WT0_IP=$(...) | Capture command output into variable; can be empty or multiline |
| grep -oP | Print matching substring using PCRE |
| grep -q | Quiet existence test, exit status |
| date +%F_%H-%M-%S | Date and time for backup filename |
| cp | Copy files; backup scope and metadata matter |
| sed -i | In-place file modification; source script not executed |
| echo ... >> | Append text, may be in wrong config context |
| sshd -t | Validate daemon syntax and key sanity |
| sshd -T | Display effective global config; Match requires context |
| systemctl restart sshd | Restart unit if available; actual service/socket differs |
| $? | Immediate previous exit code |
| ss -lnt | Numeric local listening TCP sockets |
| systemctl status ssh.service ssh.socket | Inspect service/socket status where applicable |

All source commands explained; destructive commands are not instructions to run on the current host. Never reuse example enrollment credentials. Verify independent recovery, policy, actual listener and authorized SSH identity before approved changes. No commands executed in this section.

[NetBird CLI](https://docs.netbird.io/get-started/cli) · [Ubuntu firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/) · [OpenSSH](https://man.openbsd.org/sshd_config)

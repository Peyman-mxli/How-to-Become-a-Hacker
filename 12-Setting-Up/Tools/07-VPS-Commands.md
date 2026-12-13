# VPS — local command reference and terminology

[Lesson](../07-VPS-Providers.md)

All examples are read-only or synthetic local activities. No real VPS provisioned, connected to or tested.

| Command or token | Meaning |
|---|---|
| cat /etc/os-release | Distribution identity |
| lscpu | Exposed processor characteristics, not physical-core guarantees |
| free -h | Available/used memory in readable units |
| df -h . | Filesystem capacity for current path |
| ip -br addr | Brief network interface/address inventory |
| ss -lnt | Local listening TCP sockets; -l listening, -n numeric, -t TCP |
| mktemp -d | Unique scratch directory |
| python3 -m http.server 8765 --bind 127.0.0.1 | Local development HTTP server, not production hosting |
| curl -i --max-time 5 http://127.0.0.1:8765/ | Local HTTP request with headers, time limit |
| git init | Initialize local repository |
| git status | Inspect working tree and staging |
| ssh -V | Installed SSH client version |

## Interpret resource units
vCPU is virtual scheduling capacity; RAM is working memory; SSD is persistent storage; bandwidth is transfer rate; monthly transfer is volume. GB is decimal and GiB binary. SSH provides authenticated encrypted transport; verify host identity separately. A firewall limits permitted traffic, and does not itself guarantee workload safety. A powered-off VM may still be billed.

No purchase, remote operations, security tests, production deployment or system changes required. See companion guides and provider policies.

[DigitalOcean pricing](https://www.digitalocean.com/pricing/droplets) · [Akamai pricing](https://www.akamai.com/cloud/pricing/cpu) · [NIST IaaS](https://csrc.nist.gov/glossary/term/Infrastructure_as_a_Service)

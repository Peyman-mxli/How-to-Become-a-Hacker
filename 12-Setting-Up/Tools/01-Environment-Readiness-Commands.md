# Section 1 — Environment Readiness Command Reference

[Lesson](../01-Introduction.md)

These supplemental commands are for owned systems only; the actual lesson specifies no mandatory commands. No commands have been executed for this section.

| Shell | Command | Token breakdown and purpose |
|---|---|---|
| PowerShell | $PSVersionTable | Automatic variable containing engine version and edition |
| PowerShell | Get-CimInstance -ClassName Win32_OperatingSystem | Get retrieves, CimInstance reads CIM objects, ClassName chooses OS class |
| PowerShell | Get-CimInstance -ClassName Win32_ComputerSystem | Read computer-system resource properties |
| PowerShell | Select-Object Caption,Version | Select named object properties |
| PowerShell | Get-PSDrive -PSProvider FileSystem | Filter provider drives to filesystem |
| Windows | wsl.exe --list --verbose | List registered WSL distributions with status and version |
| Linux | cat /etc/os-release | Read distro metadata file |
| Linux | uname -r | Kernel release |
| Linux | free -h | Memory display in human-readable units |
| Linux | df -h . | Filesystem space for current directory in readable units |
| Linux | command -v git | Resolve executable/command availability |
| Linux | python3 --version | Report installed interpreter version |
| PowerShell | Join-Path $root "baseline.json" | Join parent and child path |
| PowerShell | Test-Path -LiteralPath $root | Existence test without wildcard interpretation |
| PowerShell | New-Item -ItemType Directory | Create directory, after checking intended path |
| PowerShell | ConvertTo-Json / ConvertFrom-Json | Serialize/parse structured data |
| PowerShell | Set-Content -LiteralPath $path | Write text; can replace content |
| PowerShell | Get-Content -Raw | Read complete text as one string |
| PowerShell | Get-FileHash -Algorithm SHA256 | Calculate digest, not trusted validation by itself |
| PowerShell | Remove-Item -LiteralPath $path | Remove only known fixture; verify final absence |

## Interpretation notes

Pipe transfers objects in PowerShell; Unix pipelines commonly transfer text streams. Select-Object does not change the underlying resource. Read-only inventory may reveal sensitive details; keep outputs private. A successful version command does not prove a tool meets all requirements. Missing commands, policy blocks and low resources are readiness findings, not permission to bypass controls. Use only reviewed installations under actual authorization.

## Research references
Checked December 11, 2026:
- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): assessment planning and technical testing.
- [NIST Rules of Engagement glossary](https://csrc.nist.gov/glossary/term/rules_of_engagement): authorization and constraints established before testing.
- [Microsoft — Comparing WSL versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions): WSL 2 uses a Linux kernel in a managed lightweight VM.
- [Docker — What is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/): container and image fundamentals.
- [OpenVPN — Access Server overview](https://openvpn.net/as-docs/installation-overview/): example of managed private-network access; product-specific pricing and deployment requirements not assessed.
- [HTB Setting Up](https://academy.hackthebox.com/course/preview/setting-up): course entry point; actual learner-supplied Section 1 is the source for this lesson.

# Windows CLI Review — Command Selection Reference

[Final lesson](../23-Beyond-this-Module.md)

| Goal | Command or syntax | Interpretation / limitation |
|---|---|---|
| Check engine | $PSVersionTable | Edition and version affect availability |
| Resolve command | Get-Command Name -All | Distinguishes aliases, applications and cmdlets |
| Read help | Get-Help Name -Examples | Check examples; docs may need online reference |
| Current path | Get-Location / cd | Relative paths depend on provider |
| Exact path test | Test-Path -LiteralPath $path | Exists, not proof of content |
| File listing | Get-ChildItem -LiteralPath $path | Objects; -File excludes directories |
| Filter | Where-Object Status -eq "Running" | Exact value comparison |
| Project | Select-Object Name,Status | Choose relevant properties |
| Order | Sort-Object Name -Descending | Sort objects by property |
| Count | Measure-Object | Count pipeline input |
| Type inspection | Get-Member | View object type, properties and methods |
| Identity | whoami / hostname | Different concepts: user and host |
| Read-only service view | Get-Service | Status is not automatically desired state |
| Registry | Get-ItemPropertyValue | Read authorized key value, not ownership proof |
| Logs | Get-WinEvent -FilterHashtable | Provider-side filtering by log, ID and time |
| Network | Get-NetIPConfiguration | Local interface configuration |
| DNS | Resolve-DnsName example.com | Name resolution; errors have multiple causes |
| HTTP | Invoke-WebRequest -Uri ... | GET only against permitted resources |
| Hash | Get-FileHash -Algorithm SHA256 | Calculate digest, compare with trusted reference if available |
| Module | Test-ModuleManifest / Get-Module | Metadata checks vs loaded state |
| Report | ConvertTo-Json / ConvertFrom-Json | Serialize / reconstruct structured records |
| Cleanup | Remove-Item -LiteralPath $path | Exact intended fixture only; verify absence |

Examples are review references, not executed commands. Use the capstone for a complete isolated sequence. Commands for actual Windows management may require OS-specific modules or authorization. Do not weaken security controls to run examples.

## References and verification
- [HTB Setting Up](https://academy.hackthebox.com/course/preview/setting-up) — official preview checked December 11, 2026; covers organization, virtualization, Windows/Linux VMs, containers, backup, server hardening and isolation. Current preview lists 22 sections; learner access and eventual section count must be checked in their interface.
- [HTB Introduction to Active Directory](https://academy.hackthebox.com/course/preview/introduction-to-active-directory) — source recommendation; already studied as portfolio Module 10.
- [Starting Point](https://app.hackthebox.com/starting-point) and [official Starting Point help](https://help.hackthebox.com/en/articles/6007919-introduction-to-starting-point) — help checked; free and premium machines coexist.
- [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines) — checked; verify that publication is permitted before sharing any challenge-specific solutions.
- [Microsoft Learn Windows PowerShell learning path](https://learn.microsoft.com/en-us/training/paths/get-started-windows-powershell/) and [scripting path](https://learn.microsoft.com/en-us/training/paths/create-modify-script-use-windows-powershell/) — checked for relevant structured follow-on study.
- [IppSec search](https://ippsec.rocks/) — checked; searchable video index.
- [UnderTheWire](https://underthewire.org/about) — checked; PowerShell-oriented wargames.

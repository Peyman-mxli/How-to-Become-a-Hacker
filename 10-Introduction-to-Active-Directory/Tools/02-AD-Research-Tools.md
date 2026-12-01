# Historical AD research tool reference

[Lesson](../02-AD-Research-Over-the-Years.md)

This is a historical tool catalog, not an execution guide. Source dates are illustrative milestones, not independently established initial release dates. Review authorized scope, repository provenance, licensing, maintenance and data handling before any future installation.

| Tool | Function |
|---|---|
| Responder | Name-resolution and authentication security research |
| Veil-PowerView / PowerView | Directory object and relationship analysis |
| PowerShell Empire / BC Security Empire | Adversary emulation framework |
| Mimikatz | Credential security research |
| CrackMapExec / NetExec | Network assessment |
| Impacket | Python network protocol implementations |
| BloodHound | Graph analysis of identity relationships |
| SpoolSample | Historical authentication-coercion proof of concept |
| Rubeus | Kerberos research |
| PingCastle | AD posture assessment and reporting |

NetExec is a later continuation of CrackMapExec per [project README](https://github.com/Pennyw0rth/NetExec/blob/main/README.md). Do not infer latest versions from the Jan 2022 source. No installations or offensive command execution. Example read-only audit: Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4768,4769,5136} -MaxEvents 20. Availability depends on auditing and host role. Event presence alone does not establish compromise. Keep sensitive logs private.

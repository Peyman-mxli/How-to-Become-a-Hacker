# Defensive identity review

[Capstone](../16-Wrapping-It-Up.md)

A directory risk review should establish authorization, gather only necessary information and record how each conclusion was verified.

| Review area | Evidence | Remediation principle |
|---|---|---|
| Privileged membership | Approved role list and actual membership | Remove obsolete or unjustified grants through change control. |
| Delegation | Effective access and owner approval | Limit scope to necessary objects and tasks. |
| Service identity | Inventory and ownership | Least privilege and managed credentials where appropriate. |
| Policy | Linked settings plus resultant policy and endpoint behavior | Verify intended and effective configuration separately. |
| Monitoring | Relevant directory and authentication telemetry | Review unusual changes and preserve useful evidence. |
| Recovery | Tested procedures and responsible owners | Maintain recovery readiness and document gaps. |

## Fictional graph example

Employee → Support group → Administrative permission. If both edges are true, review the access route. If a grant is removed, the illustrated route disappears; other paths may persist. Confirm data freshness and effective access, obtain approval, record a rollback plan, and retest.

## Optional read-only command recap (not executed in Section 16)

In an authorized Windows environment with appropriate modules and permissions:

```powershell
whoami /groups
Get-CimInstance Win32_ComputerSystem | Select-Object Name,Domain,PartOfDomain
Test-ComputerSecureChannel
gpresult /r
```

Group listing reports current token groups, not a complete entitlement inventory. Domain membership and secure channel do not establish policy enforcement. gpresult reports resultant policy for its applicable context; additional endpoint tests may be necessary. Avoid collecting or exposing private data. Microsoft guidance: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory

No additional lab or command execution was performed in the closing lesson.

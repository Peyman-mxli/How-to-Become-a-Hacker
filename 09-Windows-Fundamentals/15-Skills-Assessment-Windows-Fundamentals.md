# 15 — Skills Assessment: Windows Fundamentals

December 1, 2026 | Assessment record | HTB module completion confirmed; final ACL execution not independently evidenced.

[Module index](README.md) · [Independent permissions verification guide](Guides/Windows-Share-Permission-Verification.md) · [Original diagram](Assets/15-Access-Control.svg) · [Offline access model](Assets/15-Access-Control-Interactive.html)

## Learning objectives

The final section applies group-based access to an SMB share, separate NTFS access control on a parent and child folder, local user/group creation, SID inspection and service configuration review. The incident scenario demonstrates that a successful backup restoration is not a substitute for preventive authorization.

The learner was provided a private, ordered lab walkthrough. No target connection, account creation, permissions change, service change or platform submission was performed by the assistant. Do not execute the assessment changes on a personal or production machine. The public record deliberately omits live target credentials, host identifiers and instance-specific answers. HTB's publication guidelines permit solutions for free Academy courses; the public preview does not explicitly establish the publication eligibility of this assessment, so this record is a conservative study and verification summary rather than an exact assessment solution dump.

## Independent technical review

- SMB share permissions and NTFS permissions are evaluated separately. For access over SMB, effective access is constrained by both layers; local filesystem access is not evaluated against the SMB share ACL.
- The default group in the classic Advanced Sharing dialog is typically Everyone with Read. Other creation mechanisms can produce different ACLs; inspect the actual ACL.
- The Security tab of filesystem properties manages NTFS permissions. Use Advanced to inspect inheritance and scope.
- Share Change includes reading, creating/modifying and deleting permitted content. NTFS Modify includes delete as well as read/write/execute. Neither is equivalent to Full Control.
- Disable inheritance at the requested folder only, convert inherited ACEs to explicit entries when appropriate, preserve required SYSTEM and administrative recovery rights, and selectively remove broad access that conflicts with the approved policy. Do not indiscriminately remove every default entry.
- A group SID and a user SID are different security identities. Account names are not SIDs. Newly created local account RIDs are assigned by the target and cannot be safely predicted. Read the actual SID values.
- Windows Update's service name is wuauserv. Service state and configuration can be inspected without modifying them.
- A real HR data policy may not permit deletion by every HR user; the lab's specified Modify permission intentionally permits deletion. Design production roles according to business requirements and test positive and negative access cases, backups and audit evidence.

## Verification commands (generic, read-only)

~~~powershell
Get-LocalUser | Select-Object Name,SID
Get-LocalGroup | Select-Object Name,SID
Get-LocalGroupMember -Group 'ExampleGroup'
Get-SmbShareAccess -Name 'ExampleShare'
Get-Acl -LiteralPath 'C:\ExampleShare' |
    Select-Object Owner,AreAccessRulesProtected,Access
Get-CimInstance Win32_Service -Filter "Name='wuauserv'" |
    Select-Object Name,DisplayName,State,StartMode,StartName,PathName
~~~

Example names/path are illustrative, not actual lab artifacts. Use a known authorized share or directory. The read-only commands are not evidence of a completed lab. Validate local vs remote access, account membership and inheritance separately. For a real approved test, use harmless disposable files, never confidential records.

## Evidence and progress

Five questions worth 100 displayed XP. Three conceptual answers supplied privately. Learner terminal output verifies both newly created SIDs. Learner successfully connected using FreeRDP 3.32.2 over OpenVPN in Ubuntu WSL2, elevated PowerShell, created the requested share, subfolder, user and group, and retrieved both SIDs. HTB completion share preview confirms module completion. Final membership, ACL and service-inspection steps were explained but not independently evidenced. Earned XP not independently audited.

## References

- [HTB Windows Fundamentals preview](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)
- [Get-SmbShareAccess](https://learn.microsoft.com/powershell/module/smbshare/get-smbshareaccess)
- [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls)
- [Get-LocalUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/get-localuser)
- [Get-LocalGroup](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/get-localgroup)
- [Windows Update service reference](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/update-management/troubleshoot-issues-with-wsus-client-agents)

References checked December 1, 2026.

## Questions and Answers

Assessment record only. The five questions concern the default share principal, the filesystem permissions tab, Windows Update service name, the created user's SID and the created group's SID. The three conceptual answers were supplied privately; both target-specific values were subsequently retrieved from the learner's assigned machine. Exact assessment prompts and target-specific answers are withheld from the public record because explicit assessment publication eligibility was not independently established. Platform module completion confirmed by the learner's share preview. Exact final ACL configuration and reward transaction remain unverified. Next: start the next recommended module in a fresh chat.

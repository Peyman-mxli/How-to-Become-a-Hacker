# Windows share permission verification

[Assessment record](../15-Skills-Assessment-Windows-Fundamentals.md) · [NTFS/share lesson](../04-NTFS-vs-Share-Permissions.md) · [Microsoft SMB ACLs](https://learn.microsoft.com/powershell/module/smbshare/get-smbshareaccess) · [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls)

For an independent authorized example, separate local group membership, SMB share ACL, parent NTFS ACL and child NTFS ACL. Review every group in the token, applicable allow/deny rules, object scope and inheritance. Simplified effective network rights are the intersection of share and filesystem rights; local access is not limited by share ACL. Modify/Change may permit deletion. Full Control also allows additional security management. Never treat names or RID patterns as proof of privilege. Keep recovery and SYSTEM access, use specific approved groups rather than unnecessary broad permissions, verify inheritance explicitly.

~~~powershell
Get-SmbShareAccess -Name 'ExampleShare'
Get-LocalGroupMember -Group 'ExampleGroup'
(Get-Acl -LiteralPath 'C:\ExampleShare').AreAccessRulesProtected
(Get-Acl -LiteralPath 'C:\ExampleShare').Access |
    Select-Object IdentityReference,FileSystemRights,AccessControlType,IsInherited,InheritanceFlags
~~~
Use an actual authorized example path and name. True AreAccessRulesProtected means inheritance is disabled. Confirm child permissions separately. Test authorized and unauthorized users on disposable data under approved change control. Audit relevant access events if configured and test recovery. No live queries or modifications.

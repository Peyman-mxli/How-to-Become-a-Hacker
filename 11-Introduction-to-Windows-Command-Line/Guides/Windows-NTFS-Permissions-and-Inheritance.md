# Windows NTFS permissions and inheritance

## NTFS permissions and inheritance

The lesson explains need-to-know access and permissions as restrictions on who may use an object and what operations are allowed.

| Permission | Meaning |
|---|---|
| Full Control | Broad read/write/delete/execute plus permission and ownership-related rights |
| Modify | Read, execute, write and delete, without full permission management |
| List Folder Contents | Folder-specific listing/traversal and related read/execute rights |
| Read and Execute | Read contents and execute permitted files |
| Write | Write data and create files or subfolders as allowed |
| Read | Read data and attributes, list applicable directories |
| Traverse Folder | Traverse a directory path subject to rights and policies |

Supplementary clarification: permissions are rights on objects; actual access depends on the security token, ACL entries, inheritance, share permissions for network access, privileges and other policies. Windows commonly grants bypass traverse checking to users; traversing is not the same as listing folder contents. Inheritance can propagate selected ACEs from a parent to children; inheritance flags and protection govern this. Disabling inheritance can preserve inherited ACEs as explicit entries or remove them, depending on the chosen operation. An ACL is not a guarantee that all access is available. Source states permission modification is deferred to Windows Fundamentals; no ACL changes needed in this exercise.

### Optional read-only ACL inspection

```powershell
Get-Acl -LiteralPath ".\Readme.md" | Select-Object Owner,AreAccessRulesProtected
(Get-Acl -LiteralPath ".\Readme.md").Access | Format-Table IdentityReference,FileSystemRights,AccessControlType,IsInherited
```

Owner identifies the owner; AreAccessRulesProtected indicates whether inheritance is protected; access rules show identity, rights, allow/deny and inherited status. Outputs depend on the host. No ACL modification, ownership changes or privilege escalation proposed. Use least privilege and authorized read-only review.

## Verified lab ACL — December 10, 2026

Get-Acl on the created Readme.md showed BUILTIN\\Administrators ownership. Expanded Access output showed three inherited Allow FullControl entries: SYSTEM, local Administrators and the assigned domain user. No permission/ownership modification. The file was subsequently removed as part of the verified isolated training-directory cleanup. These observations are not proof of domain administrator membership.

## Further reading (official documentation links)
- [FileSystem provider](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_filesystem_provider)
- [Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)
- [New-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/new-item)
- [Get-Content](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-content)
- [Rename-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/rename-item)
- [Remove-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-item)
- [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl)
- [FileSystemRights](https://learn.microsoft.com/en-us/dotnet/api/system.security.accesscontrol.filesystemrights)

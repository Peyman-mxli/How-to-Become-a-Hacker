# 14 — Working with Files and Directories — PowerShell

December 10, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](13-User-and-Group-Management.md)

## File and directory command reference

The supplied lesson introduces the following commands. Aliases are shell-dependent; inspect with Get-Alias. In Windows PowerShell 5.1, sc is normally an alias for Set-Content, not Service Control; use sc.exe for the latter. mkdir can be a function rather than an alias; inspect Get-Command mkdir.

| Cmdlet | Common Windows PowerShell shortcuts | Purpose |
|---|---|---|
| Get-Item | gi | Retrieve an item itself |
| Get-ChildItem | ls, dir, gci | Enumerate children |
| New-Item | ni, mkdir, md (directory shortcuts) | Create file/directory or provider-specific item |
| Set-Item | si | Set item value (provider dependent; not general file attribute editing) |
| Copy-Item | copy, cp, ci | Copy item |
| Move-Item | move, mv, mi | Move item (supplementary command) |
| Rename-Item | ren, rni | Rename within location |
| Remove-Item | rm, del, rmdir, ri | Delete item |
| Get-Content | cat, type, gc | Read content |
| Add-Content | ac | Append content |
| Set-Content | sc | Replace file content |
| Clear-Content | clc | Empty content without deleting file |
| Compare-Object | diff, compare | Compare input object collections, e.g. lines read from two files |
| Get-Acl | — | Inspect access control (supplementary) |

Get-Item returns a filesystem object with properties; Get-Content returns the contents (normally one string per line). Get-ChildItem is not recursive unless requested. New-Item -ItemType Directory/File specifies type; -Name supplies a name, -Path a location. Avoid -Force when creating practice items; it may alter existing files. Quote paths containing spaces. . denotes current directory, .. parent, and $env:USERPROFILE the current user's profile. -LiteralPath prevents wildcard expansion. -Path can interpret wildcard characters. Use Get-Help for syntax. Windows PowerShell 5.1 and PowerShell 7 can have different text encoding defaults; use -Encoding UTF8 when appropriate, noting the UTF-8 BOM difference.

## Course scenario — security SOP directory

The source describes a training security chief's request for a parent SOPs directory in Documents with three nested folders and four Markdown files. These are source illustrations, not files verified on the active host.

```text
SOPs/
├── Readme.md
├── Cyber Sec/
│   └── Cyber-Sec-draft.md
├── Physical Sec/
│   └── Physical-Sec-draft.md
└── Training/
    └── Employee-Training-draft.md
```

The source asks for a four-line template containing a title placeholder, date placeholder, author and draft version. It uses New-Item to create each file and Add-Content to append the header; Get-Content (cat) reads it back. The Cyber Sec draft is subsequently renamed Infosec-SOP-draft.md. The source also demonstrates renaming five Desktop text files to Markdown using the object pipeline. Changing extensions does not convert file content or format.

### Original practice plan (historical; actual evidence below)

Use an isolated, newly created user-owned directory, not existing real documents or Desktop files. Verify the actual location and check that the proposed practice root does not already exist before creation. Use a different unused directory if it exists. Commands below are examples for stepwise execution on the authorized target. This was the original plan; the verified execution is recorded below.

```powershell
Get-Location
Test-Path -LiteralPath "$env:USERPROFILE\Documents\HTB-S14-Training"
New-Item -ItemType Directory -Path "$env:USERPROFILE\Documents\HTB-S14-Training"
Set-Location "$env:USERPROFILE\Documents\HTB-S14-Training"
New-Item -ItemType Directory -Name "Physical Sec"
New-Item -ItemType Directory -Name "Cyber Sec"
New-Item -ItemType Directory -Name "Training"
New-Item -ItemType File -Path ".\Readme.md"
New-Item -ItemType File -Path ".\Physical Sec\Physical-Sec-draft.md"
New-Item -ItemType File -Path ".\Cyber Sec\Cyber-Sec-draft.md"
New-Item -ItemType File -Path ".\Training\Employee-Training-draft.md"
Get-ChildItem -Recurse
tree /F
```

The next illustrative command writes a header only to a newly created file. Repeat for the other newly created drafts if desired; Add-Content appends, so repeated execution duplicates the header.

```powershell
Add-Content -LiteralPath ".\Readme.md" -Value @'
Title: Insert Document Title Here
Date: x/x/202x
Author: Training user
Version: 0.1 (Draft)
'@
Get-Content -LiteralPath ".\Readme.md"
Add-Content -LiteralPath ".\Readme.md" -Value "Status: Under review"
Get-Content -LiteralPath ".\Readme.md"
Rename-Item -LiteralPath ".\Cyber Sec\Cyber-Sec-draft.md" -NewName "Infosec-SOP-draft.md"
Get-ChildItem -LiteralPath ".\Cyber Sec"
Copy-Item -LiteralPath ".\Readme.md" -Destination ".\Readme-copy.md"
Compare-Object (Get-Content -LiteralPath ".\Readme.md") (Get-Content -LiteralPath ".\Readme-copy.md")
Set-Content -LiteralPath ".\Readme-copy.md" -Value "Revised training draft"
Get-Content -LiteralPath ".\Readme-copy.md"
Clear-Content -LiteralPath ".\Readme-copy.md"
Get-Item -LiteralPath ".\Readme-copy.md"
```

Compare-Object on line arrays reports differences; empty output here means no reported line differences, not byte-level equality or a cryptographic integrity check. Set-Content replaces existing contents; Clear-Content empties a file but leaves it present. Confirm exact destination and expected file before writing. Copy/Move/Rename operations must not overwrite existing unrelated data.

### Bulk rename — source and improved scoped preview

Source uses Get-ChildItem -Path *.txt piped to Rename-Item -NewName with a script block replacing .txt with .md. In PowerShell -replace is regex-based, so an unescaped dot matches any character and an unanchored expression can match outside the suffix. A safer example within an isolated practice directory is:

```powershell
Get-ChildItem -File -Filter "*.txt" | Rename-Item -NewName { $_.Name -replace '\.txt$','.md' } -WhatIf
```

$_ is the current pipeline object; .Name is its filename. The regex escapes the dot and anchors the extension at the end. -WhatIf previews supported changes; verify no name collisions before actually executing. Never bulk rename files in another user's Desktop or a production folder.

### Cleanup plan

Verify the intended file list first and delete only newly created training files. Use -LiteralPath and no -Force. Remove empty child folders only after file removal, then leave the training directory and remove the empty root. Verify Test-Path returns False for the exact root. If unexpected content appears, stop rather than recursively deleting it. The assessment requires actual create/edit/remove practice; verified evidence follows.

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

## Assessment status

All three responses supplied privately; create/edit/remove practical completed and root absence verified. 90 available question XP; earned XP and platform acceptance unconfirmed. Public notes omit assessment answers, credentials and temporary endpoints. Next topic: finding/filtering file content.

## Learning aids

![Eight original panels](Assets/14-Files-and-Directories.svg)

- [File lifecycle](Guides/PowerShell-File-and-Directory-Lifecycle.md)
- [NTFS permissions](Guides/Windows-NTFS-Permissions-and-Inheritance.md)
- [Command reference](Tools/14-Files-and-Directories-Commands.md)
- [Three offline interactive views](Assets/14-Files-and-Directories-Interactive.html) — browser runtime not tested.

## Verified practical — December 10, 2026

### SSH connection recovery

The original session became unresponsive when the assigned target changed. The learner returned to local Windows PowerShell, entered WSL2, observed the tun0 interface using ip -br addr, and successfully tested TCP port 22 against the new assigned endpoint with nc -zv -w 5. SSH authentication as the supplied lab account succeeded; hostname returned ICL-WIN11. Independent host-key verification was not evidenced. Temporary network addresses and credentials are excluded.

### Creation and editing

The learner verified the profile location and confirmed the training directory was absent (Test-Path False), then created and entered it. The first attempt to create three directories using -Name with an array failed with ParameterBindingException, CannotConvertArgument: -Name expects a single String. Using -Path (String[]) corrected the issue.

```powershell
Get-Location
Test-Path -LiteralPath "$env:USERPROFILE\Documents\HTB-S14-Training"
New-Item -ItemType Directory -Path "$env:USERPROFILE\Documents\HTB-S14-Training"
Set-Location "$env:USERPROFILE\Documents\HTB-S14-Training"
New-Item -ItemType Directory -Path "Physical Sec","Cyber Sec","Training"
New-Item -ItemType File -Path "Readme.md","Physical Sec\Physical-Sec-draft.md","Cyber Sec\Cyber-Sec-draft.md","Training\Employee-Training-draft.md"
Add-Content -Path "Readme.md","Physical Sec\Physical-Sec-draft.md","Cyber Sec\Cyber-Sec-draft.md","Training\Employee-Training-draft.md" -Value @'
Title: Insert Document Title Here
Date: 12/10/2026
Author: Training user
Version: 0.1 (Draft)
'@
Get-Content -Path "Readme.md","Physical Sec\Physical-Sec-draft.md","Cyber Sec\Cyber-Sec-draft.md","Training\Employee-Training-draft.md"
Rename-Item -LiteralPath ".\Cyber Sec\Cyber-Sec-draft.md" -NewName "Infosec-SOP-draft.md"
Get-ChildItem -LiteralPath ".\Cyber Sec"
Copy-Item -LiteralPath ".\Readme.md" -Destination ".\Readme-copy.md"
Compare-Object (Get-Content -LiteralPath ".\Readme.md") (Get-Content -LiteralPath ".\Readme-copy.md")
Move-Item -LiteralPath ".\Readme-copy.md" -Destination ".\Training\Readme-copy.md"
tree /F
Set-Content -LiteralPath ".\Training\Readme-copy.md" -Value "Revised training draft"
Get-Content -LiteralPath ".\Training\Readme-copy.md"
Clear-Content -LiteralPath ".\Training\Readme-copy.md"
Get-Item -LiteralPath ".\Training\Readme-copy.md"
```

The header author is generalized above. Actual output verified three subdirectories, four initially empty drafts and four copies of the four-line header. Renamed draft verified at 89 bytes. Tree confirmed the copied file in Training and absent from the root; the original remained. Compare-Object and Set-Content/readback were reported done, but their exact outputs were not supplied. No byte-level equality or exact revised text independently verified. Get-Item confirmed the copied file remained present at zero bytes following Clear-Content. Bulk extension rename was not performed.

### Read-only NTFS inspection

```powershell
Get-Acl -LiteralPath ".\Readme.md"
(Get-Acl -LiteralPath ".\Readme.md").Access | Format-Table IdentityReference,FileSystemRights,AccessControlType,IsInherited
```

Observed owner: BUILTIN\Administrators. Displayed ACEs for NT AUTHORITY\SYSTEM, BUILTIN\Administrators and the assigned domain user (generalized) each showed FullControl, Allow, IsInherited True. These entries apply to the observed file and are not evidence of domain administrator rights. No permission or ownership changes performed.

### Cleanup

```powershell
Get-ChildItem -LiteralPath "$env:USERPROFILE\Documents\HTB-S14-Training" -Recurse -Force
Remove-Item -LiteralPath ".\Readme.md",".\Cyber Sec\Infosec-SOP-draft.md",".\Physical Sec\Physical-Sec-draft.md",".\Training\Employee-Training-draft.md",".\Training\Readme-copy.md"
Remove-Item -LiteralPath ".\Cyber Sec",".\Physical Sec",".\Training"
cd ..
Remove-Item -LiteralPath "$env:USERPROFILE\Documents\HTB-S14-Training"
Test-Path -LiteralPath "$env:USERPROFILE\Documents\HTB-S14-Training"
```

Pre-deletion inventory showed exactly three child directories and five expected files (four 89-byte drafts plus zero-byte copy, totaling 356 bytes). The learner removed named items without -Recurse or -Force on deletion. Final Test-Path False verifies the training root is absent. The required create/edit/remove exercise is completed; all 12 summarized milestones performed, with the evidence limitations noted above. No unrelated files or permission modifications were targeted. Three assessment responses supplied privately; platform acceptance and earned XP unconfirmed.

## Further reading (official documentation links)
- [FileSystem provider](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_filesystem_provider)
- [Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)
- [New-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/new-item)
- [Get-Content](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-content)
- [Rename-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/rename-item)
- [Remove-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-item)
- [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl)
- [FileSystemRights](https://learn.microsoft.com/en-us/dotnet/api/system.security.accesscontrol.filesystemrights)

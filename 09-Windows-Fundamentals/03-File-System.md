# 03 — File System

Module 09 | Section 3/15 | November 29, 2026 | One mandatory +20 question; acceptance pending.

[Module index](README.md) · [Filesystem guide](Guides/Windows-Filesystems.md) · [NTFS permissions guide](Guides/NTFS-Permissions.md) · [icacls reference](Tools/04-Icacls.md) · [Offline simulator](Assets/03-Filesystem-Interactive.html)

**Mandatory answer first: bob.smith.** The theoretical lesson lists NT AUTHORITY\SYSTEM and Administrators with full control; the actual lab question seeks the additional local account WS01\bob.smith. Four independent published walkthroughs explicitly report bob.smith. Earlier preliminary suggestion SYSTEM was corrected after external verification. No live RDP or submission acceptance confirmed.

## Filesystem architecture

A filesystem organizes file names, directories, metadata, storage allocation and access. Applications call OS filesystem APIs; the filesystem maps operations to storage. Permissions, recovery and auditing depend on the filesystem and system configuration.

![Original framed filesystem diagrams](Assets/03-Filesystem.svg)

The supplied lesson focuses on FAT12, FAT16, FAT32, NTFS and exFAT. FAT12/16 are legacy formats but still occur on specialized media. Windows also supports other formats, including ReFS in supported configurations.

| Format | Approximate introduction | Typical use |
|---|---|---|
| FAT12 | 1980s | Floppy disks, legacy media |
| FAT16 | 1980s | Early DOS storage |
| NTFS | 1993 | Windows NT 3.1 onward, modern system volumes |
| FAT32 | 1996 | Broad device compatibility |
| exFAT | 2006 | Large files on removable media |

FAT32 uses 32-bit allocation table entries, with 28 bits available for cluster addressing. Clusters are units of allocation. FAT32 is widely supported by Windows (starting with Windows 95 OSR2 rather than the original release), macOS, Linux, cameras and consoles. Maximum individual file size is 4 GiB minus one byte (4,294,967,295 bytes); volume size is a separate limit. It has no native NTFS-style ACLs, compression, EFS or metadata journaling. External encryption may protect content.

exFAT extends removable-media compatibility to large files, using a 64-bit file size field. Standard exFAT does not provide NTFS-style ACLs or metadata journaling.

NTFS provides granular file/folder access control, large volumes/files, richer metadata, metadata journaling for crash consistency, compression and per-file EFS encryption on supported Windows editions. Device compatibility varies; some mobile devices, cameras and older TVs cannot access NTFS natively. Journaling is not a complete security audit trail, not a guarantee of recovering unsaved data and not a backup. NTFS change journal and security event auditing serve distinct purposes.

| Feature | FAT32 | exFAT | NTFS |
|---|---|---|---|
| >4 GiB files | No | Yes | Yes |
| Native per-file ACLs | No | No | Yes |
| Metadata journal | No | No | Yes |
| Native file compression | No | No | Yes |
| Native per-file encryption | No | No | EFS on supported editions |
| Typical use | Older removable media | Modern removable media | Windows systems |

Original example: a 6 GiB video cannot fit as one file on FAT32 even if 100 GiB is free; exFAT or NTFS can support it assuming adequate space and device support. A 1 GiB document fits all three formats under the same assumption. For student records, select an appropriate access-controlled filesystem and encryption/backup policies; NTFS alone does not guarantee confidentiality.

Read-only inventory, no installation:
~~~powershell
Get-Volume | Select-Object DriveLetter,FileSystem,FileSystemLabel,SizeRemaining,Size
~~~
~~~cmd
fsutil fsinfo volumeinfo C:
~~~
fsutil may require an elevated prompt; use Get-Volume if available without changing privileges. Neither example formats a volume. Formatting is destructive and not required.

## NTFS permissions

A security descriptor includes owner, discretionary ACL (DACL), and potentially system ACL (SACL) for auditing and integrity labels. An ACL contains access control entries (ACEs), each associating a security principal with rights, scope and allow/deny type. Principals are identified internally by security identifiers (SIDs). A user's access token includes user and group SIDs. Windows evaluates requested rights against applicable ACEs and other controls; the existence of a single allow ACE is not a full effective-access calculation.

| Basic permission | Meaning |
|---|---|
| Full Control | Read, execute, write, delete, change permissions and take ownership where applicable |
| Modify | Read, execute, write, delete; not normally change ACL or ownership |
| List Folder Contents | List/traverse folders, folder-specific inheritance semantics |
| Read & Execute | Read content, list folders and execute files where allowed |
| Write | Create/write file or folder data and attributes as permitted |
| Read | View contents and applicable metadata |
| Traverse Folder | Navigate a path to a descendant without necessarily listing intermediate folders |

The provided archive example C:\Users\bsmith\Documents\webapps\backups\backup_02042020.zip illustrates traversal distinct from directory listing. Most users normally have Bypass traverse checking (SeChangeNotifyPrivilege); target-file permissions still apply. Do not mistake traverse for read access. Deletion can also depend on DELETE_CHILD on the parent. List Folder Contents and Read & Execute overlap but differ in inheritance scope. The supplied source is a simplified permission summary.

Explicit permissions are placed directly on an object; inherited permissions flow from a parent under inheritance flags. Administrators use inheritance for consistency, with limited documented exceptions. Disabling inheritance can copy or remove inherited ACEs depending on selected operation. Deny and allow interactions depend on rights and ACE order; explicit deny precedes explicit allow in canonical DACL order, followed by inherited entries. Do not assume all deny entries always override all allow entries. Effective access depends on group membership, inheritance, requested rights, ownership and additional policy.

## icacls — display and manage access control

Use File Explorer > Properties > Security > Advanced to inspect permissions, inheritance, owner and Effective Access. Or use the built-in icacls command. ACL = access control list; the lesson describes the utility as Integrity Control Access Control List. Microsoft documents its DACL and integrity-level functionality.

~~~cmd
icacls C:\Windows
icacls C:\Users
icacls .
~~~

icacls alone does not identify a path; use a path such as "." for the current directory. Supplied theoretical Windows directory output interpreted:

| Principal | Root permission | Inheritable entries |
|---|---|---|
| NT SERVICE\TrustedInstaller | F | CI IO F |
| NT AUTHORITY\SYSTEM | M | OI CI IO F |
| BUILTIN\Administrators | M | OI CI IO F |
| BUILTIN\Users | RX | OI CI IO GR GE |
| CREATOR OWNER | No root ACE shown | OI CI IO F |
| ALL APPLICATION PACKAGES | RX | OI CI IO GR GE |
| ALL RESTRICTED APPLICATION PACKAGES | RX | OI CI IO GR GE |

The root SYSTEM ACE in this example is Modify, while its separate inherit-only ACE applies Full Control to eligible descendants. Protected child DACLs and other ACEs can change the outcome. CREATOR OWNER is a placeholder SID used in inheritable entries, not a normal user.

| Inheritance marker | Function |
|---|---|
| CI | Container inherit (subdirectories) |
| OI | Object inherit (files) |
| IO | Inherit only; not effective on current object |
| NP | No propagate; limits propagation beyond immediate child |
| I | Inherited entry |

| Permission | Meaning |
|---|---|
| F | Full access |
| D | Delete |
| N | No access |
| M | Modify |
| RX | Read and execute |
| R | Read |
| W | Write |
| GR | Generic read |
| GE | Generic execute |

Supplied C:\Users example: SYSTEM and Administrators have OI CI F; Users and Everyone have RX on the root and separate OI CI IO GR GE entries. The lesson demonstrates granting joe:F without OI/CI, then removing joe's ACE. This changes the root ACE but does not create an inheritable ACE. Do not change C:\Users or C:\Windows for practice. Instead, use a synthetic folder with an existing account on an owned isolated test environment.

~~~cmd
mkdir "%TEMP%\NTFS-Lesson-Demo"
icacls "%TEMP%\NTFS-Lesson-Demo"
~~~

Optional isolated example only, not necessary for homework, assuming a dedicated test account exists:
~~~cmd
icacls "%TEMP%\NTFS-Lesson-Demo" /grant "DemoReader:R"
icacls "%TEMP%\NTFS-Lesson-Demo" /grant:r "DemoReader:(OI)(CI)R"
icacls "%TEMP%\NTFS-Lesson-Demo" /remove:g DemoReader
~~~
/grant adds rights; /grant:r replaces explicit allow grants for the principal; /remove:g removes allow entries (not deny); /remove removes both kinds. /deny adds explicit deny entries and removes conflicting explicit grants; /inheritancelevel:e enables inheritance, :d disables and copies, :r disables and removes inherited ACEs (check installed help for version syntax); /setowner changes owner subject to permissions. /T recurses, /C continues on errors, /save and /restore preserve DACLs; /verify checks canonical ordering and ACL length consistency. /setintegritylevel configures mandatory integrity labels, separate from DACL rights. Avoid bulk changes, preserve existing ACLs and verify before/after. In PowerShell quote principal:permission arguments containing parentheses.

Read-only PowerShell alternatives:
~~~powershell
Get-Acl -LiteralPath 'C:\Users' | Format-List Owner,AccessToString
(Get-Acl -LiteralPath 'C:\Users').Access |
    Select-Object IdentityReference,FileSystemRights,AccessControlType,IsInherited,InheritanceFlags,PropagationFlags
~~~

## Application to UniTrack and ProTrack-MX

For a hypothetical Windows-hosted project, separate executable code, logs, configuration secrets and database backups. Service account needs only required access; ordinary users should not modify executable directories, secrets or backups. Use least privilege, review inherited ACEs, and validate effective access. Avoid granting Full Control to Everyone or ordinary users. NTFS protects local files; Flask/Supabase application authorization remains a separate control. No project or actual ACL changes performed.

## References

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Microsoft filesystem comparison](https://learn.microsoft.com/en-us/windows/win32/fileio/filesystem-functionality-comparison)
- [exFAT specification](https://learn.microsoft.com/en-us/windows/win32/fileio/exfat-specification)
- [FAT and NTFS overview](https://learn.microsoft.com/en-us/troubleshoot/windows-client/backup-and-storage/fat-hpfs-and-ntfs-file-systems)
- [File security and access rights](https://learn.microsoft.com/en-us/windows/win32/fileio/file-security-and-access-rights)
- [Bypass traverse checking](https://learn.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/bypass-traverse-checking)
- [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls)
- [Local accounts](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/local-accounts)
- [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl)
- [HTB free training](https://www.hackthebox.com/hacker/htb-for-beginners) · [publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

### Question 1 (+20)
What system user has full control over the c:\users directory?

~~~text
bob.smith
~~~

**Explanation:** Published target ACLs show WS01\bob.smith with F (Full Control); some show different inheritance flags. The theoretical example's built-in SYSTEM is not the expected extra local account. The learner can verify using icacls C:\Users inside the assigned RDP session. No permission change is needed.

**Sources:** [4bh1-03](https://github.com/4bh1-03/htb-academy-cjca-writeups/blob/main/Windows%20Fundamentals/README.md), [Yannis](https://yannis-mlgrn.gitbook.io/writeups/hackthebox/htb-academy-windows-fundamentals), [TheHackerWitch](https://thehackerwitch.com/hackthebox-write-up-windows-fundamentals/), [Luis Rodrigues](https://github.com/luisrodrigues154/Cyber-Security/blob/master/HackTheBox_Academy/Windows_Fundamentals/notes.md).

**Verification:** Four published sources agree on the username; theoretical output separately confirms built-in SYSTEM access. Live assigned workstation and HTB acceptance/XP pending. Temporary target address and password omitted. Next: submit and advance to Section 4.

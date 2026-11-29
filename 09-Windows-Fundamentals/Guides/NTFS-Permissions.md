# NTFS permissions and inheritance

[Lesson](../03-File-System.md) · [Microsoft file security](https://learn.microsoft.com/en-us/windows/win32/fileio/file-security-and-access-rights)

Security descriptors identify owner, DACL (access rules) and optional SACL (audit/integrity). An ACE associates a principal SID with rights and flags. Access tokens include user/group SIDs; requested access is evaluated against applicable rules. Full Control includes read, write, execute, delete, permission changes and ownership rights; Modify normally excludes ACL/ownership changes. RX reads/executes; Read views; Write adds/modifies data; List Folder Contents lists/traverses folders with folder-specific inheritance; Traverse Folder navigates path without necessarily listing intermediate folders. Bypass traverse checking is normally assigned; final file access still needs permission. Parent DELETE_CHILD may authorize deletion. Explicit and inherited entries are distinct. Canonical DACL ordering is explicit deny, explicit allow, inherited entries by inheritance level; effective access is not just one ACE or a universal deny-wins rule.

OI files, CI directories, IO inherit only, NP limit further propagation, I inherited. Example synthetic ACE DemoReader:(OI)(CI)(RX) applies to current directory and eligible files/subdirectories, subject to other ACLs. IO excludes current object. A protected DACL may block inheritance. Inspect File Explorer Properties > Security > Advanced > Effective Access.

~~~powershell
(Get-Acl -LiteralPath 'C:\Users').Access |
  Select-Object IdentityReference,FileSystemRights,AccessControlType,IsInherited,InheritanceFlags,PropagationFlags
~~~

Read-only; do not modify C:\Users. For an owned test project, grant the service account only needed rights, protect secrets and backups, keep ordinary users from modifying application binaries. Separate application authorization from filesystem permissions. [Traverse checking](https://learn.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/bypass-traverse-checking).

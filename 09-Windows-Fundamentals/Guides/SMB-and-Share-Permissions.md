# SMB and NTFS share authorization

[Lesson](../04-NTFS-vs-Share-Permissions.md) · [Microsoft SMB overview](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview) · [File access rights](https://learn.microsoft.com/en-us/windows/win32/fileio/file-access-rights-constants)

SMB connects clients to server resources over TCP 445 (legacy NetBIOS TCP 139). SMB1 is obsolete; SMB2/3 improve protocol efficiency, SMB3 supports encryption. Signing protects integrity; encryption protects confidentiality. Use supported versions, patching and scoped connectivity.

Share ACL: Read, Change, Full Control. NTFS DACL: Full Control, Modify, Read & Execute, List Folder Contents, Read, Write and special rights. For SMB access, both must permit each operation; local direct path access uses NTFS. RDP local path differs from RDP UNC access. Example Share Read plus NTFS Full Control permits remote reads only. Share Full Control plus NTFS Read still only permits read. Share Read plus NTFS Write may grant neither operation. Actual rights depend on tokens, ACE order and scope; inspect effective access, don't just rank permission labels.

Advanced rights: traverse/execute, list/read data, read/write basic or extended attributes, create files/write data, create directories/append data, delete child, delete object, read/change DACL, take ownership. Owner typically has implicit permission to read/change DACL, not automatic Full Control of data. Parent DELETE_CHILD can affect deletion. Inheritance can be protected. A gray GUI checkmark can indicate inherited rights; inspect Advanced Security.

Optional isolated GUI: create synthetic folder, Properties > Sharing > Advanced Sharing > Share this folder > Permissions. Set dedicated authorized group and minimum access; Security tab controls NTFS. Share name, concurrent limit and comment configurable. NAS serves files; SAN provides block storage to host; server volume commonly holds share. Desktop shares can be legitimate. Never grant Everyone Full Control on production to imitate historical training. Administrative shares C$, ADMIN$ and IPC$ may be present; hidden suffix is not access control. No state change required for homework.

For a school application, protect student data, backups and secrets; make approved reports readable only to appropriate groups. Share and NTFS permissions are separate from application-level authorization.

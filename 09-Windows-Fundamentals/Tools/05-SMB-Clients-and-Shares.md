# SMB clients and Windows share inventory

[Lesson](../04-NTFS-vs-Share-Permissions.md) · [Samba manual](https://www.samba.org/samba/docs/current/man-html/smbclient.1.html) · [mount.cifs manual](https://man7.org/linux/man-pages/man8/mount.cifs.8.html)

Existing Linux tools first (authorized lab only; LAB_SERVER placeholder):
~~~bash
command -v smbclient
smbclient -L LAB_SERVER -U htb-student
smbclient '//LAB_SERVER/Company Data' -U htb-student
~~~
-L lists shares, -U selects account, quote names with spaces, password prompt avoids plaintext command history. At smb prompt help, ls, exit. Share discovery does not imply access rights.

Optional read-only mount with existing helper:
~~~bash
command -v mount.cifs
mkdir -p "$HOME/htb-share-demo"
sudo mount -t cifs '//LAB_SERVER/Company Data' "$HOME/htb-share-demo" -o username=htb-student,ro
sudo umount "$HOME/htb-share-demo"
~~~
-t cifs selects filesystem, -o options, ro read-only client mount; server rights still apply. Dedicated empty mount point avoids masking existing Desktop contents. Prompt for password. Check VPN route and helper support, especially WSL2. Do not force legacy SMB1. If optional mounting is required and helper missing, supplied lesson suggests cifs-utils via package manager; no installation necessary for questions.

Windows built-in:
~~~cmd
net share
compmgmt.msc
eventvwr.msc
~~~
~~~powershell
Get-SmbShare
Get-SmbShareAccess -Name 'Company Data'
Get-Acl -LiteralPath 'C:\Users\htb-student\Desktop\Company Data'
~~~
net share maps shares to local paths. UNC example \\LAB_SERVER\Company Data differs from local path. C$ root administrative share, ADMIN$ Windows administrative share, IPC$ communication endpoint; access depends on configuration and authorization. No actual connections or changes performed.

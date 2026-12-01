# 04 — NTFS vs. Share Permissions

Module 09 | Section 4/15 | November 30, 2026 | Three mandatory questions, +20 each displayed; acceptance pending.

[Module index](README.md) · [SMB guide](Guides/SMB-and-Share-Permissions.md) · [Windows audit guide](Guides/SMB-Firewall-and-Auditing.md) · [SMB client reference](Tools/05-SMB-Clients-and-Shares.md) · [Offline simulator](Assets/04-Share-Permissions-Interactive.html)

## Mandatory answers first

SMB; Event Viewer; C:\Users\htb-student\Desktop\Company Data. All three directly supported by the learner's supplied section (SMB introduction, Event Viewer explanation and net share output). No live lab needed to identify them. Target timer shown as negative; live availability and submission acceptance not verified.

## SMB and the security context

Server Message Block is a client/server network protocol for shared files, directories, printers and other services. Modern SMB commonly uses TCP 445; legacy NetBIOS session transport uses TCP 139. Client requests are serviced by the Windows SMB server, which accesses local filesystem or printer resources and responds. SMB1 is obsolete; SMB2 improved efficiency; SMB3 supports encryption. Signing protects integrity; encryption protects confidentiality and integrity; policies and negotiated capabilities matter. Windows popularity can influence attacker incentives, but the lesson's historical market share is not a current measurement. Malware is an umbrella term; a virus is specifically self-replicating code that infects a host, not simply any malicious software. The legacy SMBv1 vulnerability associated with EternalBlue (MS17-010) is a historical example of the need for patching and segmentation, not an exploitation exercise. Excessively writable network shares can amplify ransomware impact. No OS is immune to malware.

![Original framed SMB and permission diagrams](Assets/04-Share-Permissions.svg)

## Two layers of authorization

Share permissions govern access through SMB. NTFS permissions govern access to local filesystem objects, including when SMB serves them. For a network request, both layers must authorize the requested operation: effective allowed operations are the intersection of the two layers' effective rights. For direct local filesystem access (including using a local path inside RDP), only the NTFS layer applies; accessing a UNC path inside RDP still uses SMB. Authentication, firewall, privileges and other controls also matter. Share ACLs and NTFS DACLs both contain ACEs associated with users/groups (security principals). See Section 3 for SIDs, inheritance and effective access.

| Share permission | Scope |
|---|---|
| Read | Read/list content and execute where permitted |
| Change | Read, add, edit and delete content, where NTFS also permits |
| Full Control | Change plus security-permission operations where NTFS permits |

| NTFS basic right | Scope |
|---|---|
| Full Control | Read/write/execute/delete and change security/ownership where applicable |
| Modify | Read/write/execute/delete |
| Read & Execute | Read and execute |
| List Folder Contents | List/traverse directory, with folder-specific inheritance |
| Read | Read content and relevant attributes |
| Write | Create/write files and folders as applicable |
| Special Permissions | Individually selected advanced access rights |

### All advanced permissions from supplied lesson

| Special permission | Interpretation |
|---|---|
| Full Control | Combined applicable rights |
| Traverse folder / execute file | Navigate intermediate folders or execute a file; target access remains separate |
| List folder / read data | List directory entries or read file content |
| Read attributes | Inspect basic attributes such as hidden, archive, system, read-only |
| Read extended attributes | Read application-specific extended attributes |
| Create files / write data | Add file to directory or overwrite/write file data |
| Create folders / append data | Add subdirectory or append file data without overwrite right |
| Write attributes | Modify basic attributes; not automatically create files |
| Write extended attributes | Modify extended attributes |
| Delete subfolders and files | FILE_DELETE_CHILD on a directory; can authorize deletion of children |
| Delete | DELETE right on the selected object; not automatically every descendant |
| Read permissions | READ_CONTROL; read owner/group/DACL security information |
| Change permissions | WRITE_DAC; change DACL |
| Take ownership | WRITE_OWNER, subject to token privileges and permitted owner identities |

Source clarification: an owner typically has implicit READ_CONTROL and WRITE_DAC, subject to applicable OWNER RIGHTS rules, not automatic Full Control over file data. Delete can depend on either object DELETE or parent DELETE_CHILD. Bypass traverse checking is normally granted; traversal does not imply listing or reading. Inherited ACEs generally flow from parent to child but can be protected or customized. Gray checkmarks may indicate inherited permissions; confirm using Advanced Security. A single ACE does not establish effective access.

## Original permission matrix example

Assume simple allow-only groups, valid authentication, no other restrictions and identical target object. Share Read + NTFS Full Control = remote read, not write; direct local NTFS access = Full Control. Share Full Control + NTFS Read = read. Share Change + NTFS Modify = modify. Share Read + NTFS Write = neither read nor write in a simplified mask comparison. Effective access is per requested right, not a universal numerical rank. Group membership, explicit/inherited allow/deny ordering, parent delete rights, ownership and other constraints may change real results. Simulator uses a simplified operation mask, not a full Windows access-check implementation.

## Creating a network share (optional authorized lab)

The supplied lesson creates Company Data on the lab desktop. Enterprise shares may be hosted on a server volume, SAN (block storage presented to a server), or NAS (network file-serving appliance). A desktop share may also be legitimate; inventory purpose rather than assuming compromise. A dual-screen arrangement is optional, not required. On an owned isolated system with authorization: create a synthetic folder with no sensitive data, Properties > Sharing > Advanced Sharing > Share this folder. Share name defaults to folder name; simultaneous user limit and comment are configurable. Permissions opens share ACL; Security opens NTFS ACL. The lesson's initial example shows Everyone: Read at share level and the student account Full Control at NTFS level, demonstrating that network writes are blocked despite local Full Control. The later example changes Everyone to Full Control to demonstrate the opposite layer. Do not reproduce broad grants on real networks; use a dedicated group and minimal rights. No need to create or alter a share for mandatory questions.

UNC path example: \\LAB-SERVER\Company Data is the network address, while C:\Users\htb-student\Desktop\Company Data is the local filesystem path in supplied lesson. Names ending in $ are hidden from ordinary browsing, not a security boundary. Administrative shares C$ and ADMIN$ typically require administrative access; IPC$ supports interprocess communications, named pipes and session functions. Availability depends on configuration.

## Linux SMB client (existing tools)

On authorized training host only, placeholders not real endpoint:
~~~bash
command -v smbclient
smbclient -L LAB_SERVER -U htb-student
smbclient '//LAB_SERVER/Company Data' -U htb-student
~~~
-L lists shares, -U supplies account, single quotes preserve spaces and slashes; password prompted interactively. The lesson uses a backslash UNC form as well. At smb prompt use help, ls and exit. Do not copy real passwords into shell history. The historical output lists ADMIN$, C$, Company Data and IPC$; not observed live. Enumeration does not mean permission to open every share.

A CIFS mount makes a remote share appear at a local mount point. Use a dedicated empty directory rather than mounting over the Desktop. The mount helper may be supplied by cifs-utils, which the lesson suggests installing only if missing. Check existing tools first; no installation required for homework. Example read-only mount in a configured authorized Linux lab:
~~~bash
command -v mount.cifs
mkdir -p "$HOME/htb-share-demo"
sudo mount -t cifs '//LAB_SERVER/Company Data' "$HOME/htb-share-demo" -o username=htb-student,ro
sudo umount "$HOME/htb-share-demo"
~~~
-t cifs specifies filesystem type, -o options, username identifies user, ro requests read-only client mount (not a substitute for server permissions). Password prompt preferred; no inline passwords. SMB negotiation must be compatible; do not force SMB1 to solve an error. WSL2 kernel/network support and VPN routes may differ. If mount helper missing and optional practice explicitly desired, lesson identifies sudo apt-get install cifs-utils; not run. No elevated or network command executed here.

## Firewall and identity

Defender Firewall profiles: Public (untrusted), Private (trusted configured network), Domain (domain-authenticated network). Inbound and outbound policy applies to profile and rule scope. SMB can be blocked by TCP port, profile, source-address restriction or network routing; it is not generally blocked just because a Linux client is outside the Windows workgroup. Workgroup is an organizational grouping, not a firewall authentication boundary. Local accounts authenticate against the hosting machine's SAM (Security Accounts Manager); domain accounts normally use Active Directory via Kerberos or NTLM as appropriate. Domain-joined computers may still authenticate local accounts. Specify correct identity context; Everyone is a broad group, not automatic anonymous access. Use approved scoped SMB-In firewall rules; do not turn off firewall or expose TCP 445 to the internet. Group Policy can centrally manage domain devices; no policy changes in this lesson.

Read-only diagnostics on owned or assigned host:
~~~powershell
Get-NetConnectionProfile
Get-NetFirewallProfile | Select-Object Name,Enabled
Get-SmbShare | Select-Object Name,Path,Description
Get-SmbShareAccess -Name 'Company Data'
Get-Acl -LiteralPath 'C:\Users\htb-student\Desktop\Company Data'
~~~
Some commands require appropriate administrative access; localized display groups may differ. Use read-only inspection rather than changing security settings. From an authorized Windows client, Test-NetConnection LAB_SERVER -Port 445 checks TCP reachability; it is not proof of successful authentication. Troubleshoot route, firewall, service, identity and both ACL layers separately.

## Monitoring shares and sessions

~~~cmd
net share
compmgmt.msc
eventvwr.msc
~~~
net share lists local shares and paths. Historical supplied output:
~~~text
C$            C:\                                      Default share
IPC$                                                   Remote IPC
ADMIN$        C:\WINDOWS                               Remote Admin
Company Data  C:\Users\htb-student\Desktop\Company Data
~~~
Computer Management > System Tools > Shared Folders > Shares, Sessions, Open Files provides inventory, connected clients and open resources. Event Viewer > Windows Logs > Security provides audited activity; logging depends on configured policies/SACLs, retention and access rights. Not every action is logged. The lesson screenshot highlights 5059 (key migration), not a dedicated SMB access event. Use 5140 (share accessed), 5145 (detailed share access check), 5142/5143/5144 (share created/modified/deleted), 4624/4625 (successful/failed logon; type 3 commonly network), 4663 (object access rights used with applicable audit configuration). An audit success does not prove malicious activity. Correlate timestamp, identity, source and logon ID; retain evidence securely.

~~~powershell
Get-SmbSession
Get-SmbOpenFile
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=5140,5145; StartTime=(Get-Date).AddHours(-1)} -MaxEvents 20
~~~
These queries require suitable access and may return no records. No audit policy or system setting changed.

## Defensive application

For hypothetical UniTrack/ProTrack-MX file exports, separate project source, secrets, student records and approved shared reports. Use a dedicated authorized group with minimum share and NTFS rights, ensure backups are not broadly writable, patch systems, disable obsolete SMB where compatible, segment file servers, enable appropriate signing/encryption, and log access. Administrative accounts are high-value targets; separate administrator identities, use MFA where appropriate and audit changes. These examples are educational, not observations about the actual projects.

## References

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Microsoft SMB overview](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview) · [SMB features](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-feature-descriptions)
- [File access rights](https://learn.microsoft.com/en-us/windows/win32/fileio/file-access-rights-constants) · [File security](https://learn.microsoft.com/en-us/windows/win32/fileio/file-security-and-access-rights)
- [SMB firewall ports](https://learn.microsoft.com/en-us/windows-server/storage/file-server/best-practices-analyzer/smb-open-file-sharing-ports) · [Secure SMB](https://learn.microsoft.com/windows-server/storage/file-server/smb-secure-traffic)
- [Samba smbclient](https://www.samba.org/samba/docs/current/man-html/smbclient.1.html) · [CIFS client](https://man7.org/linux/man-pages/man8/mount.cifs.8.html)
- [Audit File Share](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-file-share) · [Audit policy events](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/advanced-audit-policy-configuration)
- [Free beginner courses](https://www.hackthebox.com/hacker/htb-for-beginners) · [HTB publication rules](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

### Question 1 (+20)
What protocol discussed in this section is used to share resources on the network using Windows? (Format: case sensitive)

~~~text
SMB
~~~
Source: supplied Section 4 introduction names Server Message Block. Official Microsoft SMB overview corroborates. Verification: direct lesson evidence; acceptance unverified.

### Question 2 (+20)
What is the name of the utility that can be used to view logs made by a Windows system? (Format: 2 words, 1 space, not case sensitive)

~~~text
Event Viewer
~~~
Source: supplied section "Viewing Share access logs in Event Viewer." Verification: direct lesson evidence; acceptance unverified.

### Question 3 (+20)
What is the full directory path to the Company Data share we created?

~~~text
C:\Users\htb-student\Desktop\Company Data
~~~
Source: supplied historical net share output maps Company Data to this filesystem path. Verification: direct lesson evidence; not a live query or confirmed submission. This path is not the UNC share name. All three answers eligible for public notes per current official free course listing and publication guidelines. Temporary endpoint and password excluded. No live access, share creation, firewall changes, installation or earned XP claimed. Next: submit, Mark Complete & Next, Section 5.

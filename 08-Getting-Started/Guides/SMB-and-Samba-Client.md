# SMB and Samba client

[Lesson](../07-Service-Scanning.md)

SMB shared files, folders, printers, IPC; TCP445 direct hosting, TCP139 NetBIOS session legacy; Samba Linux/Unix implementation. Source Windows 7 SP1 reported via smb-os-discovery; EternalBlue historical SMBv1 weakness addressed by MS17-010, OS/port alone not proof. Source Linux Samba 4.6.2, host GS-SVCSCAN, signing enabled not required; no exact OS match and limited open/closed port conditions; two-hop traceroute. Hardening: supported software, disable obsolete SMBv1 where possible, appropriate signing/encryption, restrict access/share permissions. Source lists print$ printer drivers, users disk share, IPC$ IPC; SMB1 disabled. Guest listing failed NT_STATUS_ACCESS_DENIED, authorized bob account accessed files in historical example; credentials and sensitive file content redacted. Listing share names is distinct from permission to read files.
| Flag/command | Meaning |
| --- | --- |
| -L | List available shares |
| -N | Suppress password prompt, not proof of anonymous access |
| -U | Authorized username |
| -p | Server port |
| ls | List |
| cd | Change remote directory |
| get | Retrieve authorized file |
| exit | Quit |
Question 3: only assigned HTB lab, use supplied bob account, prompt for password, list shares and choose actual permitted share. Access explicitly requested flag folder and retrieve flag.txt only; do not enumerate unrelated credentials or publish answer/endpoint. No target spawned in supplied text, no result yet. Official https://www.samba.org/samba/docs/current/man-html/smbclient.1.html ; https://www.samba.org/. Check command -v smbclient; if missing Ubuntu package smbclient, install only if needed. If denied verify actual share, intended account and supplied lab credentials; don't guess or brute force. Use synthetic staging/least privilege for projects.

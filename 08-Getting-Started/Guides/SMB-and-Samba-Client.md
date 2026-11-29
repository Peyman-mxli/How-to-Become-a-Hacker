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
Question 3: only assigned HTB lab, use supplied bob account, prompt for password, list shares and choose actual permitted share. Access explicitly requested flag folder and retrieve flag.txt only; do not enumerate unrelated credentials or publish answer/endpoint. Target subsequently spawned and learner retrieved the requested flag; exact answer omitted. Official https://www.samba.org/samba/docs/current/man-html/smbclient.1.html ; https://www.samba.org/. Check command -v smbclient; if missing Ubuntu package smbclient, install only if needed. If denied verify actual share, intended account and supplied lab credentials; don't guess or brute force. Use synthetic staging/least privilege for projects.


## Learner evidence

SMBClient installed in learner environment; share listing with `-N -L` returned print$, users and IPC$, with SMB1 disabled. Learner authenticated with course-provided bob credentials (password omitted), listed authorized users share and located flag directory. Ctrl+C exited SMBClient; running cd flag in Bash failed because the remote directory was not local. Reconnected and ran cd flag, ls, get flag.txt, exit; downloaded 33-byte file then `cat flag.txt` returned the exercise token. Token omitted. All three answer values verified from learner terminal evidence; platform acceptance, lesson completion and XP award not separately confirmed. No assistant-run network activity.

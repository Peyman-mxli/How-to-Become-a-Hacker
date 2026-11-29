# 07 — Service Scanning

Source: learner-supplied HTB Getting Started Section 7/23. Original explanations and technical clarifications. +10 lesson reward and three required +20 questions displayed. Source initially showed target not spawned and Pwnbox offline. Learner subsequently completed all three lab tasks; verified evidence below. No scan, authentication, file download or installation by assistant. Previous Section 6 optional banner retrieved from learner evidence; submission acceptance not separately supplied. Scope: assigned training target only; public notes redact credentials, exact flags and temporary endpoints.

![Original service scanning atlas](Assets/07-Service-Scanning.svg)

[Offline port-state reference and scan comparison](Assets/07-Service-Scanning-Interactive.html). Download and open locally; conceptual no network access. [Visual library](Assets/README.md).

## 1. Service discovery and Nmap
Nmap is a free network discovery and security auditing utility. Discovery determines reachability; scanning classifies ports; enumeration identifies services/configuration; fingerprinting infers software/OS; vulnerability assessment evaluates weaknesses; exploitation is distinct and requires explicit scope. TCP/UDP each use 16-bit 0–65535, port 0 reserved in normal wire traffic; local bind(0) selects an available ephemeral port, not necessarily first above 1024. Historical versions 7.80/7.91 not install recommendations. Default port selection top 1000 TCP; privileged default generally SYN, unprivileged connect. Do not assume port label proves actual service.
| Option | Meaning |
| --- | --- |
| -sV | Service/version probes |
| -sC | Default scripts |
| -p 8080 | Specified TCP port |
| -p- | Ports 1–65535 |
| -sT | TCP connect scan |
| -sU | UDP scan |
| -O | OS fingerprinting |
| -A | OS/version/default scripts/traceroute |
| --script | Select scripts |
| -oN | Save normal-format text |
| Port | Service | Historical reported version |
| --- | --- | --- |
| 21 | FTP | vsftpd 3.0.3 |
| 22 | SSH | OpenSSH 8.2p1 Ubuntu 4ubuntu0.1 |
| 80 | HTTP | Apache httpd 2.4.41 |
| 139 | NetBIOS/SMB | Samba smbd 4.6.2 |
| 445 | SMB | Samba smbd 4.6.2 |
Source historical basic 995 closed, five open, 2.19s; full ports + versions + scripts 65,530 closed, same five open, 233.68s. Latency 0.11s; not current lab measurements. open accepts connection; closed responds but no listener; filtered means unable to classify due to filtering or related conditions; other states unfiltered, open|filtered, closed|filtered. TCP simplified SYN→SYN-ACK/open, RST/closed, no reply or filtering-related ICMP/filtered. Fingerprinting compares responses to known signatures. CPE Common Platform Enumeration. OpenSSH package 1:8.2p1-4ubuntu0.1 associated with Ubuntu Focal 20.04 per official records https://lists.ubuntu.com/archives/focal-changes/2020-June/019005.html ; clue not proof. Historical course release date April 23 2020. OS scan warning when no open and closed port pair, percentage guesses not certainty; source distance two hops. Backports/custom banners matter. 
Read-only installation checks: command -v nmap; nmap --version. If required in Ubuntu, sudo apt update then sudo apt install nmap; review changes. Windows official installer https://nmap.org/download.html ; WSL dedicated lab connection route required or Pwnbox. For assigned exercise only set TARGET to current authorized lab IP; no historical or old target reuse. Question 1 targeted TCP 8080 version scan; Question 2 complete TCP port selection plus service detection on assigned single host, no unrelated networks. Record observed results and no assumptions. Official https://nmap.org/book/man.html ; https://nmap.org/book/man-briefoptions.html ; https://nmap.org/book/man-port-scanning-techniques.html. No commands executed by assistant. For owned projects verify expected exposure in authorized staging.

## 2. Scripting engine
NSE Lua-based script extensions; -sC default category, --script selects scripts, -sV service probes, -A OS/version/default scripts/traceroute. Review each script documentation, behavior and scope; default does not mean entirely passive. 
| Script | Purpose |
| --- | --- |
| banner | Service identification |
| ftp-anon | Anonymous FTP availability |
| ftp-syst | FTP system information |
| http-title | Page title |
| http-server-header | HTTP Server header |
| smb-os-discovery | Reported OS |
| smb2-security-mode | SMB signing configuration |
| nbstat | NetBIOS information |
| smb2-time | Server time |
Source Citrix local locate scripts/citrix yields brute-xml, enum-apps-xml, enum-apps, enum-servers-xml, enum-servers script filenames. Local file database lookup, not scan; stale database possible. CVE-2019-19781 cited by course as Citrix vulnerability assessment context, not part of required tasks. General syntax described by course; use only approved scripts on assigned host. No brute force, vulnerability exploit, broad subnet or aggressive scan needed for mandatory questions. Script outputs: anonymous FTP allowed and code 230, pub listing; FTP STAT reports IPv4-mapped client address, user, ASCII type, bandwidth/timeout, plaintext channels, connection count; HTTP header/title PHP info; NetBIOS name, SMB signing enabled not required, time and unknown fields. Observations not confirmed vulnerabilities; historical example only. Official https://nmap.org/book/nse.html ; https://nmap.org/nsedoc/ ; https://nmap.org/book/nse-usage.html. No script executed. For projects check approved service configuration, do not expose debug info.

## 3. Banner grabbing
The prior Netcat lesson is directly applicable. Historical 220 (vsFTPd 3.0.3) means FTP ready, implementation and reported release; -n numeric/no lookup, -v verbose. A banner can be customized and packages can be patched without upstream version change. Source mentions --script=banner combined with -sV; no need to scan the historical /24 example. Use single assigned target only. Source PHP 7.4.3 phpinfo page title discloses runtime/config and paths, avoid production disclosure. 

## 4. FTP
FTP TCP21 control, separate data connection (active server initiates, passive client connects to advertised endpoint); FTP client -p requests passive in source, options vary. FTP vs SFTP: SFTP separate SSH-based protocol; ordinary FTP plaintext. Banner 220 (vsFTPd 3.0.3) historical; previous Netcat guide [Netcat](Netcat-and-Banner-Grabbing.md). -n numeric/no name resolution, -v verbose. Nmap source ftp-anon and ftp-syst checks; anonymous login allowed, pub accessible, historical file revealed credentials (redacted, no reuse). Anonymous publishing can be legitimate; sensitive content and excessive permissions are risks. 
| Interactive command | Meaning |
| --- | --- |
| ls | List remote directory |
| cd pub | Change remote directory |
| get filename | Retrieve authorized file |
| pwd | Remote working directory |
| exit | Close session |
| Code | Meaning |
| --- | --- |
| 220 | Service ready |
| 230 | Login successful |
| 227 | Passive mode |
| 150 | Preparing data transfer |
| 226 | Transfer complete |
| 250 | Requested file action completed |
| 221 | Closing control connection |
Historical 227 tuple (10,129,42,253,158,60) means host + high and low port bytes, 158*256+60=40508; example only. Listing permissions drwxr-xr-x, file -rw-r--r--, owner/group ftp, source 18-byte file; 150 opens data connection, 226 complete. FTP session timeout 300s in historical STAT, plaintext control/data. Do not publish passwords or confidential evidence. [RFC 959](https://www.rfc-editor.org/rfc/rfc959). Use encrypted approved SFTP for real sensitive file transfer. No FTP exercise required; no actual login or download. For UniTrack/ProTrack-MX public folders must not contain credentials.

## 5. SMB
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

## 6. SNMP
Simple Network Management Protocol monitors/manages devices and servers; typical UDP161 queries, 162 notifications. Manager queries agent, agent returns managed objects; OID identifies item, MIB defines object structure. Source sysName.0 = 1.3.6.1.2.1.1.5.0, historical name gs-svcscan. v1/v2c plaintext community strings, v3 supports cryptographic auth/privacy with noAuthNoPriv/authNoPriv/authPriv levels; v3 does not automatically encrypt. Source snmpwalk -v 2c -c [authorized community] [host] [OID]; -v protocol version, -c community string, host, subtree OID. Tool walks managed subtree. Source second community query timed out, not proof of absence; no response could be access policy or routing. Default/weak community strings and exposed process args, routing, bound services and installed versions can disclose sensitive info. Restrict management interfaces, approved authPriv, least privilege, avoid secrets in process args and logs. Source historical dictionary tool references separate guide, no guessing exercise required. Official https://www.net-snmp.org/wiki/index.php/Snmpwalk ; check command -v snmpwalk if needed, Ubuntu snmp package. No install or queries. For own projects restrict monitoring metadata.

## 7. Community-string tool
Source introduces onesixtyone as a community-string dictionary testing utility and mentions dict.txt. It tests legacy SNMP access configurations; successful responses can reveal system identification. The historical sample reports Linux kernel 5.4.0-66-generic x86_64 and hostname, different historical host from prior example. Response is evidence of accepted community at that time, not proof of current configuration or permission. Do not guess credentials or scan beyond explicit authorization. This activity is not required for any of the three mandatory questions; no execution, dictionary download or install. Defensive use: audit known configurations through approved administration procedures, disable legacy community exposure, restrict management networks and use SNMPv3 authPriv where supported. Project source https://github.com/trailofbits/onesixtyone ; Net-SNMP https://www.net-snmp.org/. If a future approved exercise requires tooling review documentation and scope first. No live target data published.

## 8. Project application
For UniTrack and ProTrack-MX, inventory expected exposed services only in approved synthetic staging, check private file permissions, restrict management services, use supported dependency versions and keep production debug pages disabled. Port/version alone not confirmed vulnerability. No project changes or audit performed.

## Supplemental technical guides
- [Nmap service scanning](Guides/Nmap-Service-Scanning.md)
- [Nmap Scripting Engine](Guides/Nmap-Scripting-Engine.md)
- [FTP service enumeration](Guides/FTP-Service-Enumeration.md)
- [SMB and Samba client](Guides/SMB-and-Samba-Client.md)
- [SNMP and Net-SNMP](Guides/SNMP-and-Net-SNMP.md)
- [Onesixtyone reference](Guides/Onesixtyone-Reference.md)
- [Netcat and banner grabbing](Guides/Netcat-and-Banner-Grabbing.md)

### Verified learner lab evidence — November 29, 2026

The learner used Ubuntu WSL2 from PowerShell. Initial Nmap discovery returned host seems down; local `ip -br addr` showed only lo and eth0, and `ip route get` selected the WSL gateway. A retry with -Pn reported filtered, no version. Learner launched OpenVPN with the existing Academy profile in a separate terminal; Initialization Sequence Completed and subsequent route via tun0 established the intended lab path. Targeted `nmap -sV -p 8080` then reported an open HTTP service and application identity without a numeric release (7.43 seconds). The subsequent full TCP version scan `nmap -sV -p-` completed in 44.86 seconds, 7 open and 65,528 closed TCP ports. It identified Telnet on a non-default port. Exact exercise answers and live target omitted from public repository. Other observed services: FTP vsftpd 3.0.3, SSH OpenSSH 8.2p1 Ubuntu package, HTTP Apache 2.4.41, Samba 4.6.2 on 139/445. These are observed identification strings, not vulnerability validation.

SMBClient installed in learner environment; share listing with `-N -L` returned print$, users and IPC$, with SMB1 disabled. Learner authenticated with course-provided bob credentials (password omitted), listed authorized users share and located flag directory. Ctrl+C exited SMBClient; running cd flag in Bash failed because the remote directory was not local. Reconnected and ran cd flag, ls, get flag.txt, exit; downloaded 33-byte file then `cat flag.txt` returned the exercise token. Token omitted. All three answer values verified from learner terminal evidence; platform acceptance, lesson completion and XP award not separately confirmed. No assistant-run network activity.

## Questions and Answers (always last)
Prerequisite: spawn assigned lab target, connect via Academy VPN in dedicated VM or Pwnbox; Windows WSL2 used previously for CLI study but check actual route. Check installed nmap and smbclient first. If absent install trusted Ubuntu packages when needed. Use only current assigned IP.
1. What version does Nmap display for the service on TCP 8080? Use targeted version detection on actual assigned host; capture VERSION column. Answer verified from learner output; exact exercise answer omitted.
2. Identify non-default Telnet port. Scan assigned host TCP ports and identify actual service, not port convention. Answer verified from learner output; exact exercise answer omitted.
3. List SMB shares; connect as bob using course-provided credentials; navigate requested flag directory and retrieve flag.txt. Use only authorized account, prompt for password; exact flag retrieved and verified, never publish in repository. 

### Reproducible authorized lab workflow
From PowerShell enter `wsl -d Ubuntu` for an existing WSL distribution, or use the dedicated VM/Pwnbox as appropriate. Check `command -v nmap` and `command -v smbclient`; only install missing tools through trusted Ubuntu packages if required. Spawn the actual Academy target first, then enter its current IP with `read -rp 'Assigned HTB IP: ' TARGET`. Verify actual lab routing (`ip route get "$TARGET"`); use Academy VPN or Pwnbox if private target inaccessible. No old endpoint reuse. Question 1: `nmap -sV -p 8080 "$TARGET"`; read VERSION field. Question 2: `nmap -sV -p- "$TARGET"`; locate telnet service row. Question 3: `smbclient -N -L "$TARGET"` to list if guest listing permitted, otherwise `smbclient -L "$TARGET" -U bob` with authorized course-provided password at prompt. Choose actual file share using `read -rp 'Authorized share name: ' SHARE`, then `smbclient "//$TARGET/$SHARE" -U bob`. Inside session `ls`, `cd flag`, `ls`, `get flag.txt`, `exit`; from local terminal `cat flag.txt`. Work in private disposable directory, avoid existing file collision; only retrieve the explicitly requested training flag. Keep exact answer and credential out of public GitHub. If access denied or route missing, stop and review actual error. All commands are instructions for learner, not execution evidence.

All three answers verified from actual learner output; acceptance not separately confirmed.

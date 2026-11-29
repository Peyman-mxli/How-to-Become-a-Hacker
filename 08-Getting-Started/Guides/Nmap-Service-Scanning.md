# Nmap service scanning

[Lesson](../07-Service-Scanning.md)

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


## Learner evidence

The learner used Ubuntu WSL2 from PowerShell. Initial Nmap discovery returned host seems down; local `ip -br addr` showed only lo and eth0, and `ip route get` selected the WSL gateway. A retry with -Pn reported filtered, no version. Learner launched OpenVPN with the existing Academy profile in a separate terminal; Initialization Sequence Completed and subsequent route via tun0 established the intended lab path. Targeted `nmap -sV -p 8080` then reported an open HTTP service and application identity without a numeric release (7.43 seconds). The subsequent full TCP version scan `nmap -sV -p-` completed in 44.86 seconds, 7 open and 65,528 closed TCP ports. It identified Telnet on a non-default port. Exact exercise answers and live target omitted from public repository. Other observed services: FTP vsftpd 3.0.3, SSH OpenSSH 8.2p1 Ubuntu package, HTTP Apache 2.4.41, Samba 4.6.2 on 139/445. These are observed identification strings, not vulnerability validation.

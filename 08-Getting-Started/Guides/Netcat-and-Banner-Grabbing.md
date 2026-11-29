# Netcat and banner grabbing

[Lesson](../06-Basic-Tools.md)

Netcat (nc/netcat) sends/receives raw TCP or UDP bytes through standard input/output; implementations differ. Not automatically SSH/HTTP aware, not inherently encrypted. Legitimate uses local connectivity, service banners, protocol debugging, owned endpoint tests, byte transfer. Prefer SFTP for sensitive files. A banner is reported identity, not vulnerability proof; backported patches, misleading or custom strings possible. Some services wait for request, e.g. HTTP.
```bash
command -v nc
command -v netcat
command -v ncat
nc -h
```
command -v locates executable; -h common help option, verify implementation. Source example, not current target:
```bash
netcat 10.10.10.10 22
```
Historical illustrative response:
```text
SSH-2.0-OpenSSH_8.4p1 Debian-3
```
SSH protocol, 2.0 protocol generation, OpenSSH implementation, 8.4p1 release, Debian-3 package/distribution info. No live request performed. TCP connection may show greeting; UDP service may require valid request; absence of response inconclusive. If tool absent use official distro package only when needed; if connection fails, check own service listening, correct port, authorization and route, do not widen scope.
| Service | Conventional TCP port | Example | Explanation |
| --- | --- | --- | --- |
| SSH | 22 | SSH-2.0-OpenSSH_8.4p1 Debian-3 | Historical SSH identification; often sent immediately. |
| SMTP | 25 | 220 mail.example.invalid ESMTP | Illustrative greeting; service ready. |
| FTP | 21 | 220 Example FTP service ready | Illustrative greeting; not authenticated. |
| HTTP | 80 | HTTP/1.1 200 OK; Content-Type: text/plain | Illustrative response after valid request, not unsolicited greeting. |
Official https://man.openbsd.org/nc ; Linux package differs. [Offline banner explorer](../Assets/06-Basic-Tools-Interactive.html). HTB optional exercise subsequently performed; no actual answer or target published. Use for owned staging diagnosis, not exposure of student records.


## Learner exercise evidence

Learner subsequently chose to perform Optional Exercise 1 (+20). Terminal evidence: `wsl -d Ubuntu` successfully launched Ubuntu after `wsl ubuntu` attempted to run a nonexistent Linux command; `command -v nc` returned `/usr/bin/nc`; apt reported netcat-openbsd 1.226-1ubuntu2 already installed (no new package installed). Netcat connected to the assigned TCP endpoint and returned an SSH 2.0 identification string identifying OpenSSH 8.2p1 and an Ubuntu package suffix. Exact exercise answer and temporary endpoint withheld from public notes. Banner evidence confirms service identification, not vulnerability or authenticated login. Submission acceptance and reward remain unconfirmed.

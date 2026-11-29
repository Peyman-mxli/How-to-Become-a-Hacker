# 05 — Common Terms

Source: learner-supplied HTB Getting Started Section 5/23. Independent original explanation, illustrative examples and explicit updates; no verbatim course reproduction. Reward +10 displayed, not confirmed earned. No mandatory questions or installations; optional local demonstration only, not executed. No real targets tested. Study only authorized environments.

![Original framed technical atlas](Assets/05-Common-Terms.svg)

[Offline interactive companion](Assets/05-Common-Terms-Interactive.html) — shell architecture, TCP/UDP delivery, port reference and OWASP categories. Download and open locally; no network calls or dependencies. [Visual library](Assets/README.md). Original conceptual recreations, not exact chat UI exports. Third-party screenshots linked, not copied.

## 1. Shell, terminal and kernel

A shell interprets commands and runs programs or scripts, giving access to OS services. Historically command lines preceded modern GUI use. Terminal displays input/output (e.g. Windows Terminal); shell interprets (Bash/PowerShell/CMD); kernel manages processes, memory, devices and networking (Linux/Windows NT); hardware CPU, RAM, storage, network. Conceptual chain user -> terminal -> shell -> programs/system calls -> kernel -> hardware. Example Windows PowerShell:
```powershell
wsl -d Ubuntu
```
Launch installed Ubuntu distro; -d selects distribution; starts configured shell. No installation needed. Windows Terminal is interface, Bash interpreter, Linux kernel OS services.

## 2. Shell implementations

| Shell | Role | Reference |
| --- | --- | --- |
| Bash | Bourne Again Shell; Bourne-compatible, variables, loops, functions, pipelines, scripting | https://www.gnu.org/software/bash/manual/ |
| sh | Standard Unix shell interface; /bin/sh can point to a different implementation | https://man7.org/linux/man-pages/man1/sh.1p.html |
| Zsh | Customizable Unix shell | https://www.zsh.org/ |
| Tcsh | Enhanced C shell | https://www.tcsh.org/ |
| Ksh | KornShell | https://github.com/ksh93/ksh |
| Fish | Friendly Interactive Shell | https://fishshell.com/ |
| PowerShell / pwsh | Cross-platform modern shell/automation; object pipelines | https://learn.microsoft.com/en-us/powershell/ |
| cmd.exe | Traditional Windows command interpreter and batch scripts | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd |
Official docs provide interface references for Bash, PowerShell and CMD; no copied screenshots. Windows PowerShell and modern pwsh differ in version and capabilities. Read-only Linux:
```bash
echo "$SHELL"
ps -p "$$" -o comm=
bash --version
cat /etc/shells
```
echo displays configured SHELL environment variable, not always current process; ps -p selects process ID $$, -o comm= outputs command name without header; bash --version version; cat /etc/shells reads recognized login shells.
```powershell
$PSVersionTable
```
Displays PowerShell version table. No execution claimed.

## 3. Getting a shell

Shell-level access means ability to issue OS commands, for example approved login using credentials or controlled authorized validation of a weakness in web application/network service. Not necessarily administrator; permissions belong to user/service account. Three categories (conceptual, no deployment or payload):
| Type | Initiator | Receiver | Behavior / defensive consideration |
| --- | --- | --- | --- |
| Reverse shell | Target process | Testing workstation | Target initiates connection; monitor unexpected outbound traffic. |
| Bind shell | Testing workstation | Target listener | Workstation initiates connection; restrict unexpected listening services and inbound access. |
| Web shell | Web client | Web application | Commands through HTTP; secure executable uploads, app privileges and monitoring. May run individual commands rather than interactive terminal. |
Reverse target initiates outbound connection; bind target process listens, workstation initiates; web shell command interaction via web app, often single-command or semi-interactive. A vulnerable file-upload handler may allow executable server-side script; restrict uploads and execution, do not deploy web shells here. Languages mentioned: Python (general scripting), Perl (text/automation), Go (compiled/network programs), Bash (shell scripts), Java (JVM apps), AWK (text processing), PHP (server-side web apps). Legitimate uses include automation and network programming. Later dedicated lesson covers shell types. Offline architecture explorer displays initiator, receiver, description and defense; no commands sent.

## 4. Ports and endpoints

Port is logical 16-bit transport endpoint number, not physical door. IP identifies host/interface, port helps demultiplex to socket/service. 2^16=65,536 values 0–65535, 0 reserved, 65,535 nonzero numbers each for TCP and UDP separate spaces. IANA system 0–1023, user 1024–49151, dynamic/private 49152–65535; OS ephemeral range may differ. Service can use nonstandard port; open port is not proof of vulnerability or service identity. Documentation address 192.0.2.10 with 22 SSH, 80 HTTP, 443 HTTPS, 445 SMB illustrates multiple services on same host. Example browser 192.0.2.20:53124 -> web server 192.0.2.10:443 TCP; response reverses endpoints. Five-tuple source IP/port, dest IP/port, transport. No packets transmitted.

## 5. TCP and UDP

TCP connection-oriented reliable ordered byte stream, sequence numbers, ACKs, retransmission, flow and congestion control. Traditional listener awaits connection. Illustrative three-way handshake:
- SYN client -> server seq 100
- SYN-ACK server -> client seq 300 ack 101
- ACK client -> server seq 101 ack 301
SYN consumes one sequence number; actual ISNs selected by endpoints. Connection established; delivery failure possible if connection breaks. UDP connectionless datagrams, no transport handshake, built-in retransmission/ordering/flow control guarantees; app may implement own reliability. UDP useful in latency-sensitive tasks but not universally faster. Examples TCP SSH/HTTP1.1/SMB, UDP DNS/media/QUIC. Model A/B/C, optional B loss: TCP may retransmit and deliver ordered bytes if connection remains viable; UDP itself does not recover B; no loss all arrive in simplified example. TCP segments do not preserve application message boundaries. No actual packet capture.

## 6. Essential service ports

Source ten rows: 20/21 TCP FTP, 22 TCP SSH, 23 TCP Telnet, 25 TCP SMTP, 80 TCP HTTP, 161 TCP/UDP SNMP, 389 TCP/UDP LDAP, 443 TCP SSL/TLS HTTPS, 445 TCP SMB, 3389 TCP RDP. Supplemental technical nuances in reference:
| Port | Service | Transport | Expansion | Purpose | Defense |
| --- | --- | --- | --- | --- | --- |
| 20/21 | FTP | TCP | File Transfer Protocol | Control normally 21; active data commonly 20; passive negotiates a data port. | Prefer approved encrypted alternative such as SFTP. |
| 22 | SSH | TCP | Secure Shell | Encrypted remote login, administration, secure file transfer. | Approved key authentication and restricted access. |
| 23 | Telnet | TCP | Telnet | Legacy normally unencrypted terminal. | Replace with SSH where possible. |
| 25 | SMTP | TCP | Simple Mail Transfer Protocol | Server-to-server mail transport. | Restrict relay and appropriate TLS policy. |
| 53 | DNS | TCP/UDP | Domain Name System | Name and record resolution. | Restrict recursion and protect infrastructure. |
| 80 | HTTP | TCP | Hypertext Transfer Protocol | Web requests/responses without transport encryption by default. | Prefer HTTPS for sensitive traffic. |
| 88 | Kerberos | TCP/UDP | Kerberos | Ticket-based authentication. | Protect credentials, time and keys. |
| 161 | SNMP | Usually UDP | Simple Network Management Protocol | Network monitoring and management; source lists TCP/UDP. | SNMPv3 security and restricted management. |
| 389 | LDAP | TCP/UDP | Lightweight Directory Access Protocol | Directory access; UDP in connectionless variants. | TLS and directory access controls. |
| 443 | HTTPS | TCP/UDP | HTTP over secure transport | HTTP/1.1 and HTTP/2 over TLS/TCP; HTTP/3 over QUIC/UDP. | Certificates, TLS and app authorization. |
| 445 | SMB | TCP | Server Message Block | File, printer and resource sharing. | Restrict exposure, patch, enforce permissions. |
| 3389 | RDP | TCP/UDP | Remote Desktop Protocol | Remote graphical desktop; source lists TCP. | Restrict access, patch, strong auth. |
| 3306 | MySQL | TCP | MySQL database protocol | Database connectivity. | Restrict access, least privilege. |
| 5432 | PostgreSQL | TCP | PostgreSQL protocol | Database connectivity. | Authentication and least privilege. |
| 8080 | HTTP alternative | TCP | Alternative web port | Common development/alternative web convention. | Verify actual service; avoid exposure. |
| Port | Service | Transport | Purpose |
| --- | --- | --- | --- |
| 67/68 | DHCP | UDP | Automatic IPv4 configuration |
| 110 | POP3 | TCP | Mail retrieval |
| 123 | NTP | Usually UDP | Time synchronization |
| 143 | IMAP | TCP | Mailbox access |
| 636 | LDAPS | TCP | LDAP protected by TLS |
| 993 | IMAPS | TCP | IMAP protected by TLS |
DNS, Kerberos etc. supplement source; source also mentions 88 Kerberos. HTTPS HTTP/3 runs on QUIC over UDP (commonly 443); RDP may use UDP; SNMP normally UDP though source lists both; LDAP UDP connectionless variants. FTP passive data not necessarily port 20. Port conventions alone not proof of service. Practice recognition through reference; no optional quiz. Nmap top ports resource cited, no scan run. IANA assignments and actual service config can differ. 

## 7. Inspect local sockets

Ubuntu WSL2 (read-only):
```bash
ss -lnt
ss -lnu
ss -lntup
```
ss socket stats; -l listening/receive-ready; -n numeric; -t TCP; -u UDP; -p process if permitted. Example fictional LISTEN 127.0.0.1:5000 (IPv4 loopback) and 0.0.0.0:8080 (all IPv4 interfaces). Reachability depends on firewall, routes and virtualization.
```powershell
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint

Get-NetTCPConnection -State Listen |
    Select-Object LocalAddress, LocalPort, OwningProcess
```
Get-NetTCPConnection TCP state, -State Listen selects listeners, Get-NetUDPEndpoint UDP endpoints, Select-Object selects LocalAddress/LocalPort/OwningProcess (PID). Pipe passes objects. No actual inspection performed.

## 8. Web server

Receives HTTP request, processes static resources or forwards to backend app, returns response. Public services provide attack surface and weaknesses may affect underlying server. Conceptual layers browser (HTML/CSS/JS) -> web server/reverse proxy (HTTP/HTTPS/TLS termination) -> app server (executes backend) -> framework (routes/authentication/authorization) -> database. May be combined. Apache HTTP Server web hosting, Nginx reverse proxy/static, IIS Windows hosting, Caddy web serving/automated HTTPS, Gunicorn Python WSGI app server. 80/443 conventional; others possible.
```http
GET /health HTTP/1.1
Host: localhost:5000
Accept: application/json
```
```http
HTTP/1.1 200 OK
Content-Type: application/json

{"status":"ok"}
```
Illustrative not observed. Method GET, path /health, version, Host and Accept headers; status 200, Content-Type, blank separator, body.

Optional local demo only in new empty disposable directory; use a unique directory if example path already exists; printf > overwrites file. No production or sensitive files:
```bash
mkdir -p "$HOME/htb-http-demo"
cd "$HOME/htb-http-demo"
printf 'Hello from my local web server\n' > index.html

python3 -m http.server 8000 --bind 127.0.0.1
```
Second terminal same Linux environment:
```bash
curl -i http://127.0.0.1:8000/
```
Expected body Hello from my local web server; not observed. mkdir -p parents; cd directory; printf writes message/newline; > file output; python3 interpreter, -m module, 8000 port, --bind 127.0.0.1 loopback; curl -i include headers. Ctrl+C stops foreground server. Python simple HTTP server serves current directory, not production. No installation or execution claimed.

## 9. Web attack surface

Interaction points: login/registration, API endpoints, search/forms, uploads, dependencies, sessions, server configuration. Security throughout design/development/deployment/maintenance. HTB historical public dashboard screenshot [source](https://cdn.services-k8s.prod.aws.htb.systems/content/modules/77/htb_main_2.jpg); historical displayed statistics not current. The source shows historical URL https://www.hackthebox.eu/home/; linked screenshot, not copied.

## 10. OWASP

Open Worldwide Application Security Project (formerly Open Web Application Security Project). Public application security resources: Top 10 risk awareness not exhaustive test methodology; WSTG testing guide, ASVS verification standard, Cheat Sheet Series secure development. Keep supplied 2021 categories as course basis. Original fictional examples and defensive guidance:
| 2021 ID | Category | 2025 relationship | Example/meaning | Defense |
| --- | --- | --- | --- | --- |
| A01 | Broken Access Control | A01 | Server permits access outside account authorization; student A reads record B. | Server-side ownership, RBAC, deny by default, test permissions. |
| A02 | Cryptographic Failures | A04 | Plaintext passwords or sensitive traffic without appropriate encryption. | HTTPS, Argon2id/scrypt, secure keys, authenticated encryption as appropriate. |
| A03 | Injection | A05 | Untrusted data alters interpreter instructions; SQL, OS, LDAP injection, XSS. | Parameterized queries, safe APIs, context-specific output encoding, validation. |
| A04 | Insecure Design | A06 | Password reset designed without adequate ownership verification. | Threat modeling, abuse cases, secure requirements/design reviews. |
| A05 | Security Misconfiguration | A02 | Production Flask debugging reveals detailed errors. | Harden settings, disable debug, restrict storage, minimize services. |
| A06 | Vulnerable and Outdated Components | A03 (broader) | Unsupported vulnerable dependencies. | Inventory, security advisories, supported tested updates, SCA. |
| A07 | Identification and Authentication Failures | A07 (renamed) | Stolen session remains valid after password change. | MFA as appropriate, password hashing, session revocation, rate limits and recovery controls. |
| A08 | Software and Data Integrity Failures | A08 (renamed) | Unverified updates or packages from untrusted sources. | Trusted repositories, verify artifacts, signed releases, protected pipelines. |
| A09 | Security Logging and Monitoring Failures | A09 (renamed) | Repeated failed admin logins go unrecorded or unnoticed. | Protected logs, actionable alerts, incident response, test monitoring. |
| A10 | Server-Side Request Forgery | A01 (consolidated) | Backend remote-image fetch crosses unintended trust boundary. | Allow approved destinations, validate resolved addresses and redirects, segment and restrict outbound access. |
Access-control diagram student A -> own record allowed, A -> B denied; server authorization mandatory. Cryptography plaintext vs appropriate encryption/hashing. Injection is mixing untrusted data with interpreter instructions; separate code/data. Safe SQLite bound value example:
```python
cursor.execute(
    "SELECT id FROM students WHERE matricula = ?",
    (matricula,)
)
```
? placeholder; (matricula,) one-element tuple; driver binds value, not SQL structure. Still need input validation and authorization; not a general cure for arbitrary SQL identifiers. SSRF conceptual backend fetcher -> approved service allowed, restricted service blocked; validate destinations/resolution/redirects and outbound policy. No exploit payloads or live tests.

## 11. OWASP 2025 current supplement

Official OWASP project identifies 2025 as latest released edition as of Nov 29 2026. Exact category titles attributed to OWASP; original explanatory text. 2021 and 2025 rankings:
| Rank | 2021 | 2025 |
| --- | --- | --- |
| A01 | Broken Access Control | Broken Access Control |
| A02 | Cryptographic Failures | Security Misconfiguration |
| A03 | Injection | Software Supply Chain Failures |
| A04 | Insecure Design | Cryptographic Failures |
| A05 | Security Misconfiguration | Injection |
| A06 | Vulnerable and Outdated Components | Insecure Design |
| A07 | Identification and Authentication Failures | Authentication Failures |
| A08 | Software and Data Integrity Failures | Software or Data Integrity Failures |
| A09 | Security Logging and Monitoring Failures | Security Logging and Alerting Failures |
| A10 | Server-Side Request Forgery | Mishandling of Exceptional Conditions |
Migration 2021 A01->2025 A01; A02->A04; A03->A05; A04->A06; A05->A02; A06->A03 (broader supply chain); A07->A07 renamed; A08->A08 renamed; A09->A09 alerting; A10 SSRF folded into A01. New A10:2025 exceptional conditions. Relationships not exact scope equivalence. Supply chain failures concern dependencies/build/repository/distribution infrastructure; verify Python/npm dependencies, GitHub Actions, build artifacts/deployment. Exceptional conditions: authorization service unavailable should not grant access because decision unavailable; fail closed for authorization, with carefully designed safety-critical availability modes. Official mapping source in references. Offline OWASP reference includes all ten 2021 items and their 2025 relationship; no live assessment.

## 12. Applications to UniTrack and ProTrack-MX

Hypothetical authorized defensive verification, not verified vulnerabilities or modifications.
| 2021 category | Project checks |
| --- | --- |
| A01 | Server permissions, Supabase RLS with synthetic accounts |
| A02 | Password hashing, HTTPS, secret handling |
| A03 | Parameterized queries and safe output |
| A04 | Roles, recovery and business rules |
| A05 | Disable production debug, appropriate storage policy |
| A06 | Python/npm inventories |
| A07 | Session revocation, login controls, MFA if applicable |
| A08 | Trusted packages, build artifacts, deployment workflows |
| A09 | Log and monitor security events |
| A10 | Review backend remote fetch features |
2025 supply chain and exception handling are additional review considerations. No real student records, client secrets or live testing. No mandatory questions; Mark Complete & Next and supply Section 6.

## Supplemental guides
- [Shells and command interfaces](Guides/Shells-and-Command-Interfaces.md)
- [Ports and service reference](Guides/Ports-and-Network-Services.md)
- [TCP and UDP fundamentals](Guides/TCP-UDP-Transport-Fundamentals.md)
- [Web servers and HTTP](Guides/Web-Servers-and-HTTP.md)
- [OWASP 2021 and 2025](Guides/OWASP-Top-10-2021-and-2025.md)

## References
- [HTB Getting Started](https://academy.hackthebox.com/course/preview/getting-started)
- [HTB Introduction to Web Applications](https://academy.hackthebox.com/module/details/75)
- [GNU Bash](https://www.gnu.org/software/bash/manual/)
- [POSIX sh](https://man7.org/linux/man-pages/man1/sh.1p.html)
- [PowerShell](https://learn.microsoft.com/en-us/powershell/)
- [Windows Terminal](https://learn.microsoft.com/en-us/windows/terminal/)
- [IANA port registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
- [UDP RFC 768](https://www.rfc-editor.org/rfc/rfc768)
- [QUIC RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html)
- [HTTP/3 RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html)
- [HTTP/3 default UDP 443 RFC 9308](https://www.rfc-editor.org/rfc/rfc9308.html)
- [Python http.server](https://docs.python.org/3/library/http.server.html)
- [OWASP Top 10:2021](https://top10.owasp.org/en/)
- [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [OWASP 2025 introduction and mapping](https://top10.owasp.org/2025/0x00_2025-Introduction/)
- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/)
- Source-provided supplemental port references: [StationX](https://www.stationx.net/common-ports-cheat-sheet/), [archived PacketLife PDF](https://web.archive.org/web/20240315102711/https://packetlife.net/media/library/23/common-ports.pdf), [NullSec Nmap default-port reference](https://nullsec.us/top-1-000-tcp-and-udp-ports-nmap-default/). These are secondary references; IANA is authoritative for assignments.

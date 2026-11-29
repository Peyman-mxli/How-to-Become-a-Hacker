# 10 — Types of Shells

Source: learner-supplied HTB Getting Started Section 10/23. Independent educational explanation, no required questions or lab in supplied section. No installation or network testing performed.

![Framed shell architecture panels](Assets/10-Types-of-Shells.svg)

[Offline shell comparison](Assets/10-Types-of-Shells-Interactive.html) — download and open locally.

## 1. Shells and remote access

A shell interprets commands and invokes operating-system facilities. Bash, sh, Zsh, PowerShell and CMD are examples. A terminal is an interface, not the interpreter itself. Remote command execution is a capability, not necessarily an interactive session. SSH and WinRM provide managed remote administration with authentication and authorization; use those for legitimate administration rather than an unauthenticated command channel.

Local WSL examples:

```bash
whoami
id
pwd
echo "$SHELL"
```

whoami prints effective username, id identifies user and groups, pwd prints current directory, SHELL is configured login shell (not necessarily the current interpreter). Source sample uid=33(www-data) gid=33(www-data) groups=33(www-data) shows a service account, not root; IDs can differ by distribution.

## 2. Reverse shell

Remote host initiates a TCP connection to a listener; command interpreter input/output is associated with the connection. Source discusses Bash TCP redirection, a named FIFO and Netcat, and PowerShell TCPClient/streams. These illustrate file descriptors, IPC and network sockets, not authentication. Source example port 1234, illustrative VPN address under tun0 (10.10.10.10/23); actual routes and interfaces vary. Source Netcat flags: -l listen, -v verbose, -n numeric/no DNS, -p local port in implementations supporting it. Netcat variants differ. A lost connection or stopped process can terminate the session. Defensive signs: unexpected outbound connections by shell processes, anomalous parent/child process chains, egress logs and unauthorized execution.

Read-only local diagnostics:

```bash
ip a
ip route
ss -ltn
ss -tn
```

ip a shows interfaces/addresses; ip route shows routing table; ss -ltn shows listening TCP numeric sockets; ss -tn shows TCP connections. A VPN tunnel address is not interchangeable with Ethernet; reachability depends on routes and firewall policies. No assigned target is needed.

## 3. Bind shell

The remote host listens and a client initiates the connection. Source describes Bash/FIFO, Python socket/subprocess and PowerShell TcpListener. Bind address 0.0.0.0 denotes all IPv4 interfaces, not a destination address; loopback 127.0.0.1 limits IPv4 local reachability. Listening on a port does not prove it is reachable through firewalls or NAT. Reconnection requires an active listener that accepts additional connections; some implementations are single-use. Reboot or process termination can remove it. Defensive controls: deny unnecessary inbound connections, inventory listeners, correlate sockets to processes and restrict service account permissions.

## 4. TTY and PTY

A TTY is a terminal interface; a PTY is a pseudoterminal pair that emulates terminal behavior. Raw socket streams do not automatically implement line editing, job control, terminal size or signal handling. Source discusses Python pty, shell job control Ctrl+Z and fg, stty raw/-echo, reset, TERM and terminal geometry. Ctrl+Z normally suspends a foreground job in a job-control shell; fg resumes it. Raw mode alters input processing; -echo disables echo. TERM describes terminal capabilities, not screen dimensions. Source values xterm-256color and 67 rows × 318 columns are illustrative. Safe local inspection:

```bash
tty
stty -a
stty size
printf '%s\n' "$TERM"
```

stty size prints rows then columns; reset or stty sane can restore ordinary local terminal settings if disturbed. Do not assume a PTY supplies SSH encryption/authentication.

## 5. Web shell

A server-side script accepts HTTP parameters and executes OS commands. Source discusses PHP, JSP and ASP, GET/POST, upload weaknesses and webroot writes. A web shell typically returns output per request rather than maintaining terminal state. It can persist on disk after reboot if not removed, but service configuration and defenses matter. Existing HTTP ports do not guarantee firewall bypass. Source illustrative roots:

| Server | Example webroot |
|---|---|
| Apache | /var/www/html/ |
| Nginx | /usr/local/nginx/html/ |
| IIS | C:\inetpub\wwwroot\ |
| XAMPP | C:\xampp\htdocs\ |

Actual roots vary by configuration. JSP process creation does not automatically print command output; ASP variants differ. Defend with non-executable uploads outside webroot, strict file-type policy, application/service isolation, least privilege, integrity monitoring, WAF/EDR, incident response and credential rotation when warranted. Do not pass untrusted input to shell execution APIs. For UniTrack and ProTrack-MX, validate uploads and use narrowly scoped backend functions, not arbitrary commands.

## 6. Comparison

| Property | Reverse | Bind | Web |
|---|---|---|---|
| Initial connection | Remote to listener | Client to remote listener | HTTP client to web server |
| Network dependency | Egress | Ingress | HTTP availability |
| Interaction | Stream | Stream | Typically request/response |
| Session lifetime | Process and connection | Listener lifetime | Script and server lifetime |
| Defense | Egress and process monitoring | Listener inventory and firewall | Upload controls and file integrity |

[Shell architecture guide](Guides/Shell-Architecture-and-Network-Direction.md) · [TTY guide](Guides/TTY-and-PTY-Reference.md) · [Web shell defense guide](Guides/Web-Shell-Defense.md)

References: https://www.gnu.org/software/bash/manual/ ; https://man7.org/linux/man-pages/man7/pty.7.html ; https://nmap.org/ncat/guide/ ; https://learn.microsoft.com/en-us/powershell/ ; https://attack.mitre.org/techniques/T1505/003/ ; https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html

## Questions and answers

No mandatory question or required lab appears in the supplied Section 10. Study documentation complete; platform completion not verified. The source's operational remote shell payloads and deployment/upgrade sequences are covered at the conceptual level, not reproduced as executable recipes. Original framed illustrations and an offline comparison; not source screenshot copies. No active commands or browser testing performed by assistant.

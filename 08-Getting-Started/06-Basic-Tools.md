# 06 — Basic Tools

Source: learner-supplied HTB Getting Started Section 6/23. Independent explanations, original examples and supplemental technical references. +10 displayed; no mandatory questions. Optional Exercise 1 +20 requests assigned server banner; subsequently performed by learner, with banner retrieval verified from supplied terminal output. No answer fabricated, private credentials published, new package installed or project modifications performed. Authorized systems only.

![Original framed technical atlas](Assets/06-Basic-Tools.svg)

[Offline banner, Tmux and Vim simulations](Assets/06-Basic-Tools-Interactive.html). Download and open locally; no network calls/dependencies. Original conceptual recreations, not pixel-identical UI exports; source screenshots described rather than copied.

## 1. Essential toolkit

| Tool | Purpose | Official source |
| --- | --- | --- |
| SSH | Secure remote access | https://www.openssh.com/ |
| Netcat | TCP/UDP communication | https://man.openbsd.org/nc |
| Ncat | Modern networking utility | https://nmap.org/ncat/ |
| PowerCat | PowerShell networking utility | https://github.com/besimorhino/powercat |
| Socat | Bidirectional data relay | http://www.dest-unreach.org/socat/ |
| Tmux | Terminal multiplexer | https://github.com/tmux/tmux |
| Screen | Alternative multiplexer | https://www.gnu.org/software/screen/ |
| Vim | Modal text editor | https://www.vim.org/ |
SSH remote administration, Netcat/Ncat communication, Tmux/Screen terminal management, Vim editing. PowerCat PowerShell alternative; Socat flexible relay. General-purpose administrative/development tools, not exclusively pentest tools. Existing Windows 11, Ubuntu WSL2 and VS Code sufficient for study.

## 2. SSH and OpenSSH

SSH secure client/server protocol TCP 22 by default; encryption, integrity, host authentication, user authentication, session. Compared to Telnet TCP23 normally plaintext and no comparable native host verification. OpenSSH client/server widely available on Linux, Windows and macOS. Host key identifies server; user key authenticates account; these are distinct. Key exchange negotiates encryption and authenticates server; encrypted session then user authentication. Password travels within protected channel. Public-key signature proves private-key possession, server verifies approved public key, private key never sent. Passphrase protects stored key, MFA can be required.
Source illustrative command (not an assigned target):
```bash
ssh Bob@10.10.10.10
```
User@host syntax, Bob username, IP example. Password prompt then Bob@remotehost#; # is configurable, not proof of root. No login performed. Reserved nonworking placeholder examples:
| Command | Purpose |
| --- | --- |
| `ssh user@server.example.invalid` | Approved account login |
| `ssh -p 2222 user@server.example.invalid` | Nonstandard port |
| `ssh -i ~/.ssh/id_ed25519 user@server.example.invalid` | Own authorized identity file |
| `ssh -v user@server.example.invalid` | Verbose diagnostics |
| `ssh -V` | Local version |
| `exit` | End remote shell |
-p port, -i identity file, -v verbose, -V version. Replace only with authorized host/account and own approved key. Never use found credentials or keys beyond explicitly authorized scope. SSH typically more stable than bare shell. Jump host approved intermediary; local forwarding exposes authorized remote service locally; remote forwarding exposes approved local service remotely; dynamic forwarding SOCKS proxy; SCP copies, SFTP manages files via SSH. Do not bypass controls or set up persistence outside explicit authorization. No forwarding or key modifications performed.
| File | Purpose |
| --- | --- |
| ~/.ssh/id_ed25519 | Example private key |
| ~/.ssh/id_ed25519.pub | Public key |
| ~/.ssh/authorized_keys | Approved public keys on server account |
| ~/.ssh/known_hosts | Recorded server identities |
| ~/.ssh/config | Client settings |
Never publish private keys, passwords, actual client credentials; verify fingerprint independently if new/changed. Protect key with passphrase and restricted access, restrict server access, least privilege, disable unused SSH, approved key authentication/MFA.
| Error | Check |
| --- | --- |
| Connection refused | Address, port, server listening |
| Connection timed out | Connectivity, routing, firewall, availability |
| Permission denied | Authorized account, authentication and key settings |
| Host identification changed | Independently verify fingerprint; never bypass blindly |
| Command not found | Check installed client |
Windows/Ubuntu read-only ssh -V; no installation today; official Windows OpenSSH guide https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-overview and Linux distro repository if required later. [OpenSSH manual](https://man.openbsd.org/ssh.1), [server config](https://man.openbsd.org/sshd_config), [SFTP](https://man.openbsd.org/sftp.1). For UniTrack/ProTrack-MX only approved administration, no project changes.

[Expanded standalone guide](Guides/SSH-and-OpenSSH.md)

## 3. Netcat and banner grabbing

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
Official https://man.openbsd.org/nc ; Linux package differs. [Offline banner explorer](../Assets/06-Basic-Tools-Interactive.html). HTB optional exercise subsequently performed by learner; exact answer and target not published. Use for owned staging diagnosis, not exposure of student records.

[Expanded standalone guide](Guides/Netcat-and-Banner-Grabbing.md)

## 4. Ncat reference

Ncat is Nmap's modern Netcat-style utility. Connect mode initiates TCP connections or sends UDP data; variants differ in flags. Supports TLS, relay/proxy features per official guide; TLS security requires correct peer verification/settings, not merely encryption. Use only approved endpoints. Source names nc/netcat/ncat but not identical. Read-only command -v ncat and ncat --help where installed. Official download https://nmap.org/download.html and https://nmap.org/ncat/guide/ ; no installation required today. On Windows Ncat is distributed with Nmap packages; use official installer if future exercise requires it, confirm version/help. If connection fails verify correct local service/address/port and network policy, not unrestricted scans. Prefer encrypted approved file transfer for sensitive information. No actual connection or file transfer. For UniTrack/ProTrack-MX use local connectivity/protocol diagnosis.

[Expanded standalone guide](Guides/Ncat-Reference.md)

## 5. PowerCat reference

PowerCat is a PowerShell-based Netcat-style networking utility mentioned as a Windows alternative. It is third-party software, not built-in PowerShell, and can be abused; inspect source and provenance, follow approved execution policy, avoid executing unreviewed downloads. Official project https://github.com/besimorhino/powercat ; verify current maintenance and compatibility before adoption. No install or execution today; no remote command or shell payloads. Windows built-in read-only Get-NetTCPConnection -State Listen and Get-NetUDPEndpoint can inspect local sockets without importing scripts. PowerShell version via $PSVersionTable. If script blocked by policy, consult administrator rather than bypassing controls. For owned project development prefer existing standard tools when sufficient.

[Expanded standalone guide](Guides/PowerCat-Reference.md)

## 6. Socat and terminal interfaces

Socat general-purpose bidirectional relay between approved endpoints, e.g. TCP/UDP, standard streams, Unix sockets, serial devices and pseudo-terminals depending on configuration/build. Unlike basic Netcat, more endpoint options. TTY terminal device interface; PTY software pseudo-terminal; interactive shell responds to ongoing input; raw network stream may lack job control, line editing/full-screen support. Source mentions stabilizing shells and transferring standalone binary after authorized execution; no shell upgrade, remote transfer, persistence or payload instructions here. No installation required. Check command -v socat and socat -V if installed; version/options depend on build. Official http://www.dest-unreach.org/socat/ ; trusted distro packages only if later needed. Verify endpoint type and permissions; don't expose listeners or disable firewall to fix errors. Use local authorized development relays where appropriate; no project or network changes.

[Expanded standalone guide](Guides/Socat-and-Terminal-Interfaces.md)

## 7. Tmux reference

Tmux server manages sessions, client attaches, session contains windows, window contains panes. Check command -v tmux; tmux -V reports version. Source sudo apt install tmux -y: sudo elevates, apt package manager, install package, -y confirms automatically; prefer reviewing changes before confirmation. No install today.
```bash
tmux
tmux new -s htb-study
tmux ls
tmux attach -t htb-study
```
tmux starts client/session, new creates session, -s name, ls lists sessions, attach connects, -t target. Use either unnamed or named start as needed; avoid nested sessions accidentally. Default prefix Ctrl+B, release then command:
| Key | Action |
| --- | --- |
| `c` | New window |
| `0 or 1` | Select numbered window |
| `%` | Left/right panes |
| `"` | Top/bottom panes |
| `Arrow keys` | Select adjacent pane |
| `n` | Next window |
| `p` | Previous window |
| `z` | Toggle pane zoom |
| `d` | Detach |
| `[` | Copy mode |
| `?` | Key bindings |
Detach retains server-side session while server alive, not guaranteed after reboot/WSL shutdown. Ctrl+B then % makes left/right, double quote top/bottom. Arrow keys select. Example three panes commands/notes/logs. From intended pane:
```bash
tmux capture-pane -p > pane-output.txt
```
capture-pane captures pane, -p stdout, > overwrites named file. Default visible pane region, not necessarily all history. Review private logs before publication. Do not capture credentials. If prefix differs, Ctrl+B ? displays keys when default active; consult config ~/.tmux.conf and official docs. If no session, tmux ls verifies. Official https://github.com/tmux/tmux/wiki/Getting-Started ; [IppSec channel](https://www.youtube.com/@ippsec) for supplementary learning (exact video URL not supplied). [Offline simulator](../Assets/06-Basic-Tools-Interactive.html). For development panes separate Flask server, local API and notes; no execution.

[Expanded standalone guide](Guides/Tmux-Reference.md)

## 8. GNU Screen reference

GNU Screen is alternative terminal multiplexer with multiple windows, split regions and detach/reattach. Default Ctrl+A prefix (Tmux Ctrl+B), .screenrc vs .tmux.conf. Check command -v screen and screen --version if installed. Typical local reference screen -S htb-study (named session), screen -ls (list), screen -r htb-study (reattach), Ctrl+A then d (detach). No actual session or installation. If detached session absent check screen -ls; session cannot be expected to survive host reboot. Official https://www.gnu.org/software/screen/manual/screen.html and distro repository. Learn Tmux first, no need to install both. Separate development/log windows for owned projects, protect sensitive terminal output.

[Expanded standalone guide](Guides/GNU-Screen-Reference.md)

## 9. Vim reference

Vim (Vi Improved) keyboard-driven modal editor; plugins and extensions possible. Normal mode is NOT read-only, editing commands modify buffer. Insert i types text, Visual v selects, command-line : accepts commands; Esc returns to Normal (or cancels command). Source vim /etc/hosts opens system hostname mapping file; do not alter system config for practice. Safe example new unique disposable file:
```bash
vim "$HOME/vim-practice.txt"
```
Choose filename not containing important data. i -> type -> Esc -> :wq saves/quits. Normal keys:
| Command | Meaning |
| --- | --- |
| `h/j/k/l` | Left/down/up/right |
| `x` | Delete character |
| `dw` | Delete through word motion |
| `dd` | Delete current line |
| `yw` | Yank through word motion |
| `yy` | Yank current line |
| `p` | Put after cursor or below line |
| `u` | Undo |
| `Ctrl+R` | Redo |
| `gg` | First line |
| `G` | Last line |
| `/text` | Search forward |
| `4yw` | Yank four word motions |
| `3dd` | Delete three lines |
| `2yy` | Yank two lines |
| `5j` | Move down five lines |
Delete normally places text in register; yank copies. Counts repeat many motions/operators. Colon commands:
| Command | Purpose |
| --- | --- |
| `:1` | Line 1 |
| `:w` | Save |
| `:q` | Quit if no unsaved changes |
| `:q!` | Discard unsaved changes and quit |
| `:wq` | Write and quit |
| `:set number` | Show line numbers |
| `:help` | Help |
:q! discards unsaved edits; do not use accidentally. :w may fail permissions; practice own writable file, don't elevate blindly. If stuck press Esc, then choose appropriate save/quit command. Built-in vimtutor if installed; command -v vim and vim --version check. Official https://www.vim.org/download.php and https://vimhelp.org/index.txt.html . [Offline mode simulator](../Assets/06-Basic-Tools-Interactive.html) stores only example memory, not actual file. Use VS Code for bigger projects, Vim for approved terminal edits. No install or file modified.

[Expanded standalone guide](Guides/Vim-Reference.md)

## 10. Visual and interactive references

Architecture atlas: professional toolkit; SSH client/server negotiation; public-key signature (key stays client); approved jump host; Netcat byte exchange; SSH banner breakdown; Socat relay; Tmux hierarchy; Tmux layouts; Vim modes; Vim buffer concept. Banner simulator four service examples, no real connection. Tmux simulator single, left/right and top/bottom layouts, active pane selection; no real terminal. Vim example Normal/Insert/Command-line, editable example buffer, simulated save/discard in memory only. Official documentation and generic terminal representations substitute for source Parrot screenshots. No browser functionality independently tested in chat.

## 11. Check tools and download references

```bash
for tool in ssh nc netcat ncat socat tmux screen vim; do
    command -v "$tool"
done
```
for iterates names; command -v reports existing executable; missing entries may produce no output. No install. PowerCat not a built-in executable; not required. [Nmap downloads](https://nmap.org/download.html), [OpenSSH](https://www.openssh.com/), [Tmux](https://github.com/tmux/tmux), [Vim downloads](https://www.vim.org/download.php), [Screen](https://www.gnu.org/software/screen/), [Socat](http://www.dest-unreach.org/socat/), [PowerCat](https://github.com/besimorhino/powercat). Source references a Netcat Windows download, cheatsheets and IppSec tmux video without supplying URLs; official references used rather than guessing exact links.

## 12. Project applications and next step

UniTrack and ProTrack-MX: SSH authorized own deployment admin; Netcat/Ncat local connectivity diagnostics; Socat controlled local relay; Tmux panes for server/API/logs/notes/Git; Vim terminal configuration/docs. Never expose production or real student data to HTB. No project changes or audit. Source Pwnbox displayed offline with 1/1 spawn, location change terminates instance, optional target time 90 minutes at capture. Do not publish live assigned endpoint. Optional Exercise 1 (+20) initially skipped, subsequently performed by learner. The historical source SSH banner differs from the actual observed banner. Submission acceptance not yet confirmed. No mandatory questions. Mark Complete & Next and supply Section 7; platform completion/reward not claimed.

## Optional exercise — verified learner evidence

Learner subsequently chose to perform Optional Exercise 1 (+20). Terminal evidence: `wsl -d Ubuntu` successfully launched Ubuntu after `wsl ubuntu` attempted to run a nonexistent Linux command; `command -v nc` returned `/usr/bin/nc`; apt reported netcat-openbsd 1.226-1ubuntu2 already installed (no new package installed). Netcat connected to the assigned TCP endpoint and returned an SSH 2.0 identification string identifying OpenSSH 8.2p1 and an Ubuntu package suffix. Exact exercise answer and temporary endpoint withheld from public notes. Banner evidence confirms service identification, not vulnerability or authenticated login. Submission acceptance and reward remain unconfirmed.

Reproduce only on the assigned authorized endpoint, using `nc <assigned-host> <assigned-port>` from Ubuntu. No additional installation is required when nc is present. Ctrl+C ends the connection.

## References

- [HTB Getting Started](https://academy.hackthebox.com/course/preview/getting-started)
- [SSH manual](https://man.openbsd.org/ssh.1)
- [Ncat users guide](https://nmap.org/ncat/guide/)
- [Tmux getting started](https://github.com/tmux/tmux/wiki/Getting-Started)
- [Vim introduction](https://vimhelp.org/intro.txt.html)
- [Module visual library](Assets/README.md)

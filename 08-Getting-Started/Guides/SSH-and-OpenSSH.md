# SSH and OpenSSH

[Lesson](../06-Basic-Tools.md)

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

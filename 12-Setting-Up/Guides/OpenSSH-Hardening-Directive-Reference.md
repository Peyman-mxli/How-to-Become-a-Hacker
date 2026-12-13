# OpenSSH hardening — every source directive

[Lesson](../11-VPS-Hardening.md) · [Earlier SSH guide](SSH-Hardening-and-Agent.md)

| Source directive | Purpose and caveat |
|---|---|
| LogLevel VERBOSE | More detailed daemon logging; protect logs and retention |
| PermitRootLogin no | Deny direct root SSH login; not local sudo |
| MaxAuthTries 3 | Maximum failed auth attempts per connection |
| MaxSessions 5 | Maximum shell/login/subsystem sessions per network connection |
| HostbasedAuthentication no | Disable host-based authentication |
| PermitEmptyPasswords no | Reject empty password strings when password method is enabled |
| ChallengeResponseAuthentication yes | Deprecated alias for KbdInteractiveAuthentication |
| UsePAM yes | Use PAM authentication and account/session processing where supported |
| X11Forwarding no | Disable X11 forwarding, not all forwarding |
| PrintMotd no | Disable daemon printing message of day; PAM may still print it |
| ClientAliveInterval 600 | Check client responsiveness after 600 seconds without received data |
| ClientAliveCountMax 0 | Modern behavior disables termination based on unanswered checks |
| AllowUsers USER | Restrict login to matching user patterns |
| Protocol 2 | Historical directive; SSHv1 removed in OpenSSH 7.6 |
| AuthenticationMethods publickey,keyboard-interactive | Require both methods in sequence |
| PasswordAuthentication no | Disable SSH password method; interactive PAM may still prompt |
| DebianBanner no | Omit Debian-specific version suffix, not entire SSH identification |

Source also suggests different port: an illustrative nondefault port reduces routine scanning noise, but does not replace authentication, patching or filtering. Restrict other services and forwarding according to real workload. Idle shell policy differs from detecting unresponsive network clients; supported ChannelTimeout settings may address channel inactivity, not proof of human activity. Check installed manual before use.

## Optional lab C — read-only configuration review
On owned disposable server with OpenSSH installed:
```bash
ssh -V
sudo sshd -t
sudo sshd -T
ss -lnt
systemctl status ssh.service ssh.socket
```
-V reports client version, not necessarily daemon version; -t checks syntax and host keys; -T prints effective global config; -C supplies connection context to evaluate Match blocks; ss -lnt lists listening TCP sockets; systemctl inspects service/socket state. No modifications. Ubuntu socket activation may govern listener binding; verify units and actual sockets. Preserve logs privately.

## Optional lab D — paper change plan
Inventory required users/services, backup all relevant config and PAM files, verify working non-root key login/sudo and independent console, enroll users before MFA, inspect effective config/includes/Match, validate and apply via distribution-specific procedure only after approval. Keep original session open, test separate login and denied cases in disposable environment, restore known-good settings if failure. Do not assume syntax success means reachable service. No restarts or configuration changes performed.
## References — checked December 13, 2026
- [Linux-PAM manual](https://man7.org/linux/man-pages/man8/pam.8.html)
- [Debian OpenSSH server manual](https://manpages.debian.org/unstable/openssh-server/sshd_config.5.en.html)
- [OpenSSH release notes](https://www.openssh.org/releasenotes.html)
- [Fail2Ban jail manual](https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html), [upstream defaults](https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf)
- [Ubuntu SSH TOTP/HOTP guide](https://ubuntu.com/os/docs/latest/how-to/security/ssh/two-factor-authentication-with-totp-or-hotp/)
- [Google Authenticator PAM](https://github.com/google/google-authenticator-libpam), [module manual](https://github.com/google/google-authenticator-libpam/blob/master/man/pam_google_authenticator.8.md)
- [SCP manual](https://man.archlinux.org/man/core/openssh/scp.1.en)

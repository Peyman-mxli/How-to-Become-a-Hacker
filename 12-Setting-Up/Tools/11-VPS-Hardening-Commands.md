# Section 11 — VPS hardening command reference

[Lesson](../11-VPS-Hardening.md)

These are source commands and reviewed inspection alternatives, not instructions to change the current host. No execution performed.

| Command / token | Meaning and caution |
|---|---|
| sudo apt update -y | Refresh package metadata; -y accepts ordinary prompts |
| sudo apt full-upgrade -y | Upgrade packages, potentially remove some |
| sudo apt autoremove -y | Remove unused automatic dependencies; preview first |
| sudo apt autoclean -y | Remove obsolete package cache archives |
| && | Continue only after preceding success; no rollback |
| apt-get -s install NAME | Simulate package installation |
| sudo apt install fail2ban | Install defensive log monitor; may start service |
| sudo cp /etc/fail2ban/jail.conf /etc/fail2ban/jail.local | Source copies stock config; may overwrite local policy, prefer minimal reviewed overrides |
| [sshd] | Active SSH jail section, not a commented header |
| enabled = true | Activate jail |
| bantime = 4w | Source example 28-day ban; assess lockout risk |
| maxretry = 3 | Matching failures within findtime, not total lifetime attempts |
| findtime | Failure counting time window |
| sudo fail2ban-client -t | Test configuration where supported |
| sudo fail2ban-client status sshd | Inspect active SSH jail |
| sudo journalctl -u fail2ban -n 20 --no-pager | Inspect recent service log entries |
| sudo cp /etc/ssh/sshd_config /etc/ssh/sshd_config.bak | Source backup; fixed path may overwrite old backup and excludes included files |
| sudo vim /etc/ssh/sshd_config | Edit daemon config; not executed |
| sudo sshd -t / sudo sshd -T | Validate syntax / inspect effective global options |
| sudo apt install libpam-google-authenticator | Install PAM module, only approved disposable environment |
| google-authenticator | Per-user enrollment; generates sensitive seed/recovery codes |
| ~/.google_authenticator | Sensitive per-user authenticator configuration |
| sudo cp /etc/pam.d/sshd /etc/pam.d/sshd.bak | Source backup; preserve actual stack and independent recovery |
| sudo vim /etc/pam.d/sshd | Edit service-specific authentication stack; not executed |
| @include common-auth | Include common auth stack |
| auth required pam_google_authenticator.so | Require authenticator module; review whole stack |
| auth required pam_permit.so | Always-success module; do not add reflexively |
| AuthenticationMethods publickey,keyboard-interactive | Require both methods |
| PasswordAuthentication no | Disable password method, not all interactive PAM |
| sudo service ssh restart | Source restart; verify actual service/socket and rollback first |
| ssh -i KEY USER@HOST | Select local private key for approved SSH login |
| scp -i KEY -r DIR USER@HOST:PATH | Recursive transfer, follows symlinks; avoid whole sensitive workspace |
| scp -P PORT | Select SSH transport port (uppercase P) |
| sha256sum FILE | Compute file digest for comparison against trusted baseline |

All 17 SSH directives are independently explained in the [directive reference](../Guides/OpenSSH-Hardening-Directive-Reference.md). No secrets, OTPs or recovery codes included. See [Fail2Ban manual](https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html), [OpenSSH manual](https://manpages.debian.org/unstable/openssh-server/sshd_config.5.en.html), [Ubuntu MFA](https://ubuntu.com/os/docs/latest/how-to/security/ssh/two-factor-authentication-with-totp-or-hotp/).

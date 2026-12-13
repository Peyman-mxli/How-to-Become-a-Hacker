# 11 — VPS Hardening

Module 12 | Section 11/22 | December 13, 2026

[Module index](README.md) · [Fail2Ban](Guides/Fail2Ban-and-Authentication-Logs.md) · [OpenSSH hardening](Guides/OpenSSH-Hardening-Directive-Reference.md) · [PAM and MFA](Guides/PAM-TOTP-and-SSH-MFA.md) · [SCP and recovery](Guides/SCP-and-Hardening-Validation.md) · [Commands](Tools/11-VPS-Hardening-Commands.md) · [Visual atlas](Assets/11-VPS-Hardening.svg) · [Offline learning](Assets/11-VPS-Hardening-Interactive.html)

## Objectives and scope
Reduce unnecessary exposed services, maintain supported packages, require strong administrative authentication, limit failed attempts and transfer approved files. Source is an SSH-only organizational VPS example, not a universal server policy. Inventory dependencies before disabling any service. Retain independent console and recovery access. Minimize sensitive data; encryption, access, retention and authorized deletion remain necessary. Practice only on owned disposable VM, not the current Windows/WSL, Docker or HTB VPN.

## Updates
The source chains apt update, full-upgrade, autoremove and autoclean with -y and &&. Update refreshes metadata, full-upgrade may remove packages, autoremove removes no-longer-required automatic dependencies, autoclean clears obsolete cached archives. -y accepts ordinary prompts; && continues only after success, not a transaction. Review simulations, maintenance window and recovery before changes; no update executed.

## Fail2Ban
Fail2Ban watches configured logs, identifies matching failures and applies configured ban actions. Install package only if needed; use a minimal local override instead of overwriting existing jail.local with a full stock file. Source uses a commented section header; an actual [sshd] section is necessary for an override. enabled activates jail; bantime 4w is four weeks; maxretry 3 counts matching failures within findtime, not every wrong attempt forever. A long ban may lock out legitimate users or shared NAT addresses. Choose measured policy, actual backend/log source and SSH port, verify filter coverage for PAM failures. OTP failures are not guaranteed to match every filter. See companion guide.

## SSH hardening
All 17 source directives explained in companion reference. Modern OpenSSH supports SSHv2 without Protocol 2; SSHv1 support was removed in 7.6. ChallengeResponseAuthentication is an older alias of KbdInteractiveAuthentication. ClientAliveInterval 600 sends a check after 600 seconds without received data; ClientAliveCountMax 0 disables connection termination in modern OpenSSH. Neither represents guaranteed human inactivity logout. MaxAuthTries is per connection, MaxSessions limits multiplexed sessions, not total users. DebianBanner no removes distribution suffix, not full version identification. Port changes are not an authentication control. Avoid applying a source configuration as a complete replacement.

## MFA and PAM
Linux PAM is a modular authentication framework. SSH delegates configured keyboard-interactive challenges and account/session checks to PAM. The source uses libpam-google-authenticator and a smartphone TOTP app. TOTP computes codes locally from a shared secret and time step (commonly six digits, 30 seconds); no Google server authorization is required for ordinary offline code generation/verification. The QR code encodes a secret and must not be sent to a third-party QR URL. Emergency codes are credentials; never publish them (all source values omitted). Every permitted user needs enrollment and working key access before enforcing MFA. Protect ~/.google_authenticator, retain recovery procedures, use time synchronization, prefer narrow acceptance windows, replay prevention and rate limiting where supported. TOTP is not phishing resistant.
Source PAM recipe comments common-auth and adds required authenticator and pam_permit. Current Ubuntu guide replaces common-auth with required pam_google_authenticator.so while retaining other required PAM controls. pam_permit always returns success and should not be added reflexively; required failure is not automatically erased by a later success but stack controls matter. Review full distribution-specific stack, preserve account/session checks and use documented procedure with independent recovery. For key plus OTP, effective SSH settings require publickey,keyboard-interactive, enabled public key/PAM/keyboard-interactive, password method disabled; keyboard-interactive is not automatically OTP unless PAM is correctly configured. No MFA changes performed.

## SCP
Secure copy uses SSH and, since OpenSSH 9.0, SFTP by default. -i chooses local identity, -r recursively copies a directory, -P sets port (SSH uses -p), user@host:path specifies destination. Verify server fingerprint, exact files, destination and permissions; recursive copy follows symlinks. Do not copy entire personal or assessment workspace indiscriminately. Compare trusted hashes of synthetic files and verify destination ownership. No transfer performed.

## Assessment and status
One supplied knowledge question worth +20 available XP; response provided privately in chat, submission/acceptance not verified. No explicit required live graded exercise. No actual software installed, accounts created, codes generated, firewall/SSH/PAM changed or VPS purchased. Supplemental examples and interactive views authored, not runtime-tested. Next: submit question and complete section, then supply Section 12/22.
## References — checked December 13, 2026
- [Linux-PAM manual](https://man7.org/linux/man-pages/man8/pam.8.html)
- [Debian OpenSSH server manual](https://manpages.debian.org/unstable/openssh-server/sshd_config.5.en.html)
- [OpenSSH release notes](https://www.openssh.org/releasenotes.html)
- [Fail2Ban jail manual](https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html), [upstream defaults](https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf)
- [Ubuntu SSH TOTP/HOTP guide](https://ubuntu.com/os/docs/latest/how-to/security/ssh/two-factor-authentication-with-totp-or-hotp/)
- [Google Authenticator PAM](https://github.com/google/google-authenticator-libpam), [module manual](https://github.com/google/google-authenticator-libpam/blob/master/man/pam_google_authenticator.8.md)
- [SCP manual](https://man.archlinux.org/man/core/openssh/scp.1.en)

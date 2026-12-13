# PAM, TOTP and SSH multi-factor authentication

[Lesson](../11-VPS-Hardening.md)

## Authentication model
PAM provides shared libraries and service-specific stacks in /etc/pam.d/. Management groups include auth (identity checks), account (eligibility), password (credential changes), session (setup/teardown). required records failure even if processing continues; requisite returns immediately on failure; sufficient may short circuit depending on prior failures; optional depends on stack context. Complex bracketed controls and includes require review. pam_permit always succeeds; not a factor. Do not indiscriminately edit system-wide PAM.

Factors include something possessed, known and inherent. SSH private key possession plus independently held OTP device provides two possession credentials in the common deployment described; key passphrase unlocks local key, not server password. Independence of devices and threat model matter. TOTP uses shared secret and time-derived counter, usually 30-second step and six decimal digits; HOTP uses event counter. TOTP can be relayed by phishing. Prefer phishing-resistant methods when available and appropriate.

## Conditional setup on disposable owned Ubuntu VM only
Official Ubuntu guide documents libpam-google-authenticator (Universe/community supported). Inspect package candidate and simulation first; if approved, install via sudo apt install libpam-google-authenticator. Each intended user runs google-authenticator as themselves, not root. Verify existing key login first. Choose time-based tokens, scan locally displayed QR into approved app or enter secret directly, verify first code, save per-user file with restricted access. File ~/.google_authenticator contains seed and recovery information. Never use external QR-generation URL or publish seed, codes or screenshots. Local code validation does not require Google network authorization.

Source prompts: save file yes; disallow replay yes; retain narrow default window (previous/current/next) unless justified; enable rate limiting (source three attempts in 30 seconds). These are illustrative module choices. Synchronize clocks rather than broaden window routinely. Recovery scratch codes are one-time credentials; store independently and securely. No actual enrollment or secrets in repository.

For supported Ubuntu version, official guide documents replacing the SSH-specific common-auth include with required pam_google_authenticator.so; retain other necessary account/session rules. Do not add pam_permit reflexively or use permissive fallback for unregistered users. Review actual distro stack and policy. Relevant effective SSH options (illustration only):
```text
PubkeyAuthentication yes
UsePAM yes
KbdInteractiveAuthentication yes
PasswordAuthentication no
AuthenticationMethods publickey,keyboard-interactive
```
Older releases may use ChallengeResponseAuthentication alias. PAM changes can affect new logins immediately; sshd changes need reviewed reload/restart. Enroll every allowed account first, preserve independent console and session, validate config and test approved fresh session. No changes on current WSL or remote HTB hosts.

## Optional lab E — offline time model
At Unix time 90 seconds and step 30 seconds, counter floor(90/30)=3. At 119 seconds counter 3; at 120 counter 4. A window of one previous and next accepts three counters, not three guesses indefinitely. This is a counter example, not a real OTP generator. No secret needed.
## Optional lab F — recovery and verification tabletop
Fictional user has tested SSH key, enrolled separate authenticator, secure recovery codes, console access and a rollback owner. Verify successful key+OTP, failure without either, recovery and re-enrollment after lost device, log behavior and approved rate limit. Do not test intentionally wrong codes on live hosts. Rotate exposed secrets, revoke old authorization, protect backups. No real authentication performed.
## References — checked December 13, 2026
- [Linux-PAM manual](https://man7.org/linux/man-pages/man8/pam.8.html)
- [Debian OpenSSH server manual](https://manpages.debian.org/unstable/openssh-server/sshd_config.5.en.html)
- [OpenSSH release notes](https://www.openssh.org/releasenotes.html)
- [Fail2Ban jail manual](https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html), [upstream defaults](https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf)
- [Ubuntu SSH TOTP/HOTP guide](https://ubuntu.com/os/docs/latest/how-to/security/ssh/two-factor-authentication-with-totp-or-hotp/)
- [Google Authenticator PAM](https://github.com/google/google-authenticator-libpam), [module manual](https://github.com/google/google-authenticator-libpam/blob/master/man/pam_google_authenticator.8.md)
- [SCP manual](https://man.archlinux.org/man/core/openssh/scp.1.en)

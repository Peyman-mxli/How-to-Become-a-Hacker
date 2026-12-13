# SCP, file handling and hardening validation

[Lesson](../11-VPS-Hardening.md)

## Transfer mechanism
SCP client transfers files over authenticated encrypted SSH; modern OpenSSH uses SFTP by default since 9.0. Source syntax scp -i KEY -r DIRECTORY USER@HOST:PATH. -i selects local identity; -r recurses (follows symlinks); -P selects nondefault port; colon separates remote destination. SSH -p uses lowercase. Passphrase unlocks key locally; if required, remote MFA is separate. Host fingerprint must be verified independently. Encryption in transit does not protect files after arrival.

## Optional lab G — synthetic transfer rehearsal
No real endpoint required. Create a new scratch directory, place only a synthetic note in it and record SHA-256:
```bash
root=$(mktemp -d) || exit 1
mkdir "$root/training"
printf '%s\n' 'Synthetic training file' > "$root/training/note.txt"
sha256sum "$root/training/note.txt"
```
For an already configured owned disposable SSH server only, conditional syntax:
```bash
scp -i /path/to/approved-key -P 22 "$root/training/note.txt" trainingadmin@SERVER_ADDRESS:~/note.txt
```
Replace placeholders and actual port; verify remote destination does not already contain valuable file. Transfer only if authorized and server identity verified; otherwise stop at hash. Compare remote digest and file ownership/permissions via approved session; expected matching bytes, not proof of all metadata. No remote connection made. Remove only known scratch file and directory after review.

## Hardening validation
Inventory listening services and owners; preserve independent recovery console; review packages, SSH and PAM effective config, Fail2Ban status and logs, test new approved access and backup restore. Verify after reboot on disposable test system. Minimize transfer scope, exclude private keys, authenticator secrets, recovery codes, tokens, personal files and client evidence. Restrict stored data access and retention. Source recommends copying entire HTB directory; use reviewed explicit allowlist instead. No purchase, real transfer, update or service restart necessary.
## References — checked December 13, 2026
- [Linux-PAM manual](https://man7.org/linux/man-pages/man8/pam.8.html)
- [Debian OpenSSH server manual](https://manpages.debian.org/unstable/openssh-server/sshd_config.5.en.html)
- [OpenSSH release notes](https://www.openssh.org/releasenotes.html)
- [Fail2Ban jail manual](https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html), [upstream defaults](https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf)
- [Ubuntu SSH TOTP/HOTP guide](https://ubuntu.com/os/docs/latest/how-to/security/ssh/two-factor-authentication-with-totp-or-hotp/)
- [Google Authenticator PAM](https://github.com/google/google-authenticator-libpam), [module manual](https://github.com/google/google-authenticator-libpam/blob/master/man/pam_google_authenticator.8.md)
- [SCP manual](https://man.archlinux.org/man/core/openssh/scp.1.en)

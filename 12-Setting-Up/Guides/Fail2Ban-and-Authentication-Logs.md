# Fail2Ban — defensive log monitoring and ban policy

[Lesson](../11-VPS-Hardening.md)

## Mechanism
A jail connects a filter (failure patterns), backend (file or journal), time window and action (often firewall enforcement). The source address is not necessarily a unique person. Shared NAT, proxies, IPv6, log formats and actual firewall backend matter. Fail2Ban is complementary to MFA and key authentication, not a replacement. Distributed attempts may evade a per-address threshold; do not promise comprehensive protection.

## Conditional installation
On an owned disposable Debian/Ubuntu system, inspect apt-cache policy fail2ban and apt-get -s install fail2ban. If approved, sudo apt install fail2ban installs package and may start a service. Check actual version with fail2ban-client --version. No install in current environment. Stock /etc/fail2ban/jail.conf is package-managed; review existing overrides, including jail.d/*.local, before changes. Source copies entire jail.conf to jail.local, which can overwrite local settings and freeze defaults; prefer a small new reviewed override.

## Illustrative jail (not applied)
```ini
[sshd]
enabled = true
maxretry = 3
findtime = 10m
bantime = 15m
```
Active [sshd] header, not commented. maxretry counts matching events within findtime. 15m is a training illustration, not the source's 4w or a universal recommendation. 4w equals 28 days; long bans may cause disruption. Check actual port, backend and filter, including PAM OTP messages. Systemd backend may need different settings from file backend. Use approved console and recovery plan before enabling a jail. Validate with sudo fail2ban-client -t where supported; inspect status with sudo fail2ban-client status sshd after activation in approved lab. Do not deliberately fail live logins to test.

## Optional lab A — synthetic threshold reasoning
Assume three matching failures at 12:00, 12:02, 12:04 for a fictional address, findtime 10 minutes. Threshold reached at 12:04, illustrative ban lasts 15 minutes. Failures at 12:00, 12:12 and 12:24 do not reach threshold in this simple model. Real filter counting and timestamp logic depend on installed implementation.
## Optional lab B — inspection only
For installed authorized sandbox: sudo fail2ban-client status; sudo fail2ban-client status sshd; sudo journalctl -u fail2ban -n 20 --no-pager. These report daemon/jail state and recent logs; may require privileges and expose private metadata. Do not publish real logs. A missing jail requires config review, not blind reset. No bans generated or removed. Recovery of an accidental ban uses trusted console and approved targeted unban, not disabling all protection.
## References — checked December 13, 2026
- [Linux-PAM manual](https://man7.org/linux/man-pages/man8/pam.8.html)
- [Debian OpenSSH server manual](https://manpages.debian.org/unstable/openssh-server/sshd_config.5.en.html)
- [OpenSSH release notes](https://www.openssh.org/releasenotes.html)
- [Fail2Ban jail manual](https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html), [upstream defaults](https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf)
- [Ubuntu SSH TOTP/HOTP guide](https://ubuntu.com/os/docs/latest/how-to/security/ssh/two-factor-authentication-with-totp-or-hotp/)
- [Google Authenticator PAM](https://github.com/google/google-authenticator-libpam), [module manual](https://github.com/google/google-authenticator-libpam/blob/master/man/pam_google_authenticator.8.md)
- [SCP manual](https://man.archlinux.org/man/core/openssh/scp.1.en)

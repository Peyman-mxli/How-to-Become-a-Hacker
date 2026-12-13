# NetBird — peers, enrollment secrets and least privilege

[Lesson](../10-Network-Security.md)

## Architecture and prerequisites
Use approved owned network, current supported client, trusted account/identity provider, recovery path and reviewed resource/route/DNS policy. NetBird control plane distributes peer information and policies; signaling negotiates paths, clients encrypt traffic with WireGuard, relays handle fallback. Self-hosted component layout varies by release; consult current official architecture rather than historical container names. Do not expose administrative dashboard or publish private key/state files.

## Optional lab C — enrollment walkthrough (planning only)
1. Review official client installation for OS and architecture. The source uses curl -fsSL URL | sh, which downloads and executes code immediately. Prefer official signed package repository instructions. If evaluating installer, download to a dedicated scratch file, inspect contents/provenance and verify provided signature/checksum where available; do not execute unreviewed scripts. No install needed.
2. Create one-off short-expiry setup key for a fictional unattended server with minimal auto-assigned group. Reusable keys may enroll multiple machines; usage limits and expiration constrain registration, not existing peer access. Ephemeral peers suit temporary machines. Extra DNS labels are optional; avoid unnecessary names. Use SSO for human devices. Current vendor recommends one-off keys. Protect key as secret; source literal omitted.
3. For an approved already-installed disposable client only, official CLI supports netbird up --setup-key-file /path/to/protected-key-file (placeholder, no actual key). Store temporary secret via approved secret store with restrictive permissions, not in command line, history, Git or screenshots. Inspect supported flag with netbird up --help. Remove temporary secret through approved cleanup after use; revoke unused enrollment key.
4. If peer approval is available and enabled, independently validate device before approval. Official docs updated October 29, 2026: Business cloud or Enterprise Commercial self-hosted license required; not Community Edition. Do not purchase for this exercise. In other editions rely on permitted enrollment, identity, restrictive groups and policies; do not assume approval gate.
5. Inspect actual peer inventory, management status, routes and assigned policies. Restrict default all-to-all policy after designing and validating narrower approved rules. Preserve legitimate recovery paths. Test both allowed and denied paths only between owned endpoints; verify SSH host identity and key authentication independently. No remote connection performed.

## Optional lab D — read-only diagnostics, installed client only
```bash
netbird version
netbird status
ip addr show wt0
ip -s link show wt0
```

Check exact CLI help if version syntax differs; status reports client state; ip addr displays assigned addresses and flags; ip -s link shows counters; wt0 is illustrative default, substitute actual interface. ifconfig wt0 is legacy equivalent and may be absent. UP is administrative state; RUNNING indicates operational condition; POINTOPOINT describes point-to-point semantics; NOARP means no ARP on interface; MTU limits packet size; inet is IPv4 address; RX/TX count received/transmitted packets and bytes. Errors/drops warrant investigation, zero traffic is not proof of failure. Connected to management does not prove a particular service works. Never publish private state, actual peer addresses, setup keys or account data.

## Troubleshooting and lifecycle
Missing interface: check installed client and actual interface name, do not fabricate wt0. Peer not authorized: verify group, approval availability, policy and identity with owner. DNS failure: inspect expected assigned name and resolver, do not change system DNS blindly. Relay path: direct connectivity may be unavailable; inspect official diagnostics and approved firewall rules. Key exposed: revoke/rotate, examine peer list, revoke unauthorized peer access separately; existing peers are not removed by key rotation. No live enrollment, client or policy changes performed.
## References — checked December 13, 2026
- [NetBird architecture](https://docs.netbird.io/about-netbird/how-netbird-works)
- [Linux installation](https://docs.netbird.io/get-started/install/linux), [CLI](https://docs.netbird.io/get-started/cli)
- [Setup keys](https://docs.netbird.io/manage/peers/register-machines-using-setup-keys), [bootstrap](https://docs.netbird.io/manage/peers/bootstrap-via-config-file), [peer approval](https://docs.netbird.io/manage/peers/approve-peers)
- [Access policies](https://docs.netbird.io/manage/access-control/manage-network-access), [Zero Trust](https://docs.netbird.io/use-cases/security/implement-zero-trust), [ports and firewalls](https://docs.netbird.io/about-netbird/ports-and-firewalls)
- [Tailscale control/data planes](https://tailscale.com/docs/concepts/control-data-planes), [access control](https://tailscale.com/docs/features/access-control)
- [Twingate architecture](https://www.twingate.com/docs/architecture), [connection flow](https://www.twingate.com/docs/client-connection-flow)
- [Ubuntu firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/), [Ubuntu SSH socket activation](https://discourse.ubuntu.com/t/sshd-now-uses-socket-based-activation-ubuntu-22-10-and-later/30189), [OpenSSH server options](https://man.openbsd.org/sshd_config)

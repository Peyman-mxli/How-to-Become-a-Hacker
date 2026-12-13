# UFW and SSH overlay hardening — safe change control

[Lesson](../10-Network-Security.md) · [SSH hardening](SSH-Hardening-and-Agent.md)

## Filtering layers
Provider firewall governs traffic at cloud boundary; host netfilter governs packet flows; overlay client implements peer policies; service listener decides local addresses/ports; application/SSH authenticates identity. All layers matter. UFW is a higher-level firewall manager, not a substitute for overlay policy. Incoming, outgoing and forwarded packets have distinct policy paths. IPv4 and IPv6 require review; effective rules may include other managers such as NetBird or Docker.

## Source UFW commands and consequences
| Source action | Interpretation |
|---|---|
| ufw --force reset | Removes existing UFW configuration and disables firewall during reset; destructive to policy |
| ufw allow in on wt0 | Permits all inbound protocols/ports on named interface under UFW rules |
| ufw default deny incoming | Default deny for unmatched inbound traffic |
| ufw default allow outgoing | Default allow for unmatched outbound traffic |
| ufw --force enable | Activates firewall, skips interactive warning |
| ufw status | Displays UFW status/rules, not all effective packet filtering |

Do not run reset, force-enable or blanket overlay allow for this lesson. An overlay is not an inherently trusted network. In a reviewed owned environment, a narrowly scoped rule can be planned for the actual SSH TCP port on the verified overlay interface, optionally restricted to approved source; consult UFW and NetBird policy documentation. Do not apply without recovery and prior rule review. Existing sessions, provider console, cloud firewall, Docker and WSL are not interchangeable.

## Source alternative SSH script, line-by-line
| Construct | Meaning / failure mode |
|---|---|
| #!/bin/bash | Bash interpreter declaration |
| WT0_IP=$(...) | Captures command output; empty or multiple addresses possible |
| ip addr show wt0 | Lists configured interface addresses |
| grep -oP with inet and lookbehind reset | Extracts matching IPv4 text; GNU PCRE dependency, not an address validator |
| SSHD_CONFIG / BACKUP_CONFIG | Shell variables holding config/backup paths |
| date +%F_%H-%M-%S | Timestamp in filename; collisions and permissions possible |
| cp | Copies main file; does not preserve every include or necessarily all metadata |
| grep -q "^ListenAddress" | Quiet test for lines starting exactly with directive; misses indentation/includes |
| sed -i substitution | In-place edit; can alter multiple directives and contexts |
| echo ... >> | Append; may land inside Match block |
| sed -i deletion patterns | Removes matched lines; unescaped dots and broad matching can remove unintended lines |
| sshd -t | Syntax and key sanity check; not listener/reachability validation |
| else cp backup; exit 1 | Attempts restore if syntax test fails, not if restart fails |
| systemctl restart sshd | Restarts named unit if available; Ubuntu may use ssh.service/socket |
| $? -eq 0 | Checks immediate prior exit code; success is not proof of reachability |

ListenAddress selects local address, not remote identity or incoming interface itself. Binding to a dynamically assigned overlay address can fail on boot before address exists; IPv6, multiple ListenAddress entries, includes and socket activation matter. Ubuntu 24.04 LTS commonly uses socket activation with generated listener settings. Do not run or improve the original automated in-place editor against live host. Use reviewed manual/distro-specific workflow in approved environment with independent rollback.

## Optional lab E — inspection only
On an already owned authorized Linux server only, with appropriate permission:
```bash
sudo ufw status verbose
sudo ufw status numbered
ip -br addr
ss -lnt
systemctl status ssh.service ssh.socket
sudo sshd -t
sudo sshd -T
```

verbose displays defaults and rules; numbered helps identify rules (do not delete by number); ss shows local listeners; systemctl checks applicable units; sshd -t validates syntax and keys; -T prints effective global configuration (Match contexts need -C). Tools/units may be absent, especially WSL. No firewall or SSH changes.

## Optional lab F — recovery and test plan
Document initial config, actual port, approved identity, provider console, known-good backup including included files, current routes and firewall, independent access and rollback owner. Validate new overlay path and host key with key authentication in separate session. Design minimal policy, test allowed and denied cases in disposable environment; verify reboot/interface-start ordering, IPv4/IPv6 and actual listeners. Apply only approved staged changes; if failure use independent console to restore full previous policy/config and correct unit. Do not close last working session or remove public recovery path prematurely. No commands modifying a live system executed.
## References — checked December 13, 2026
- [NetBird architecture](https://docs.netbird.io/about-netbird/how-netbird-works)
- [Linux installation](https://docs.netbird.io/get-started/install/linux), [CLI](https://docs.netbird.io/get-started/cli)
- [Setup keys](https://docs.netbird.io/manage/peers/register-machines-using-setup-keys), [bootstrap](https://docs.netbird.io/manage/peers/bootstrap-via-config-file), [peer approval](https://docs.netbird.io/manage/peers/approve-peers)
- [Access policies](https://docs.netbird.io/manage/access-control/manage-network-access), [Zero Trust](https://docs.netbird.io/use-cases/security/implement-zero-trust), [ports and firewalls](https://docs.netbird.io/about-netbird/ports-and-firewalls)
- [Tailscale control/data planes](https://tailscale.com/docs/concepts/control-data-planes), [access control](https://tailscale.com/docs/features/access-control)
- [Twingate architecture](https://www.twingate.com/docs/architecture), [connection flow](https://www.twingate.com/docs/client-connection-flow)
- [Ubuntu firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/), [Ubuntu SSH socket activation](https://discourse.ubuntu.com/t/sshd-now-uses-socket-based-activation-ubuntu-22-10-and-later/30189), [OpenSSH server options](https://man.openbsd.org/sshd_config)

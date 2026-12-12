# Proxmox Mail Gateway (PMG) — email filtering infrastructure

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. All procedures and expected outputs are unexecuted examples for authorized disposable environments. No purchase or change to the learner's computer is required.

## Definition
PMG is a separate mail proxy/filter platform, not a hypervisor or mailbox server. It sits on an approved mail transport path and analyzes messages according to policy. SMTP transports messages; a gateway can apply spam/malware filtering, rule-based decisions, quarantine and logging. A mailbox server stores user mail; PMG protects the flow rather than replacing mailboxes.

## Architecture
Approved sender → SMTP gateway → filtering/policy → approved mailbox server. Outbound processing can also be configured. DNS MX records tell senders which hosts accept mail; changing them alters live mail delivery and requires organizational authorization. TLS secures transport where supported, not the complete message lifecycle.

## Installation planning
Download official PMG ISO, verify checksum and requirements; create dedicated disposable VM on private network; attach ISO; installer partitions selected virtual disk, so never attach host disk. Configure credentials and private management; consult current official documentation for UI address/port. Keep production mail routes, DNS records and public ports unchanged. Actual mail gateway deployment requires approved mail relays, TLS, anti-abuse settings and operational monitoring. No such setup is required in this lesson.

## Example — offline policy exercise
Design a fictional decision table, without sending email:
| Message | Observation | Decision |
|---|---|---|
| Demo A | Known synthetic sender, ordinary text | Allow under fictional policy |
| Demo B | Suspicious attachment indicator | Quarantine for review |
| Demo C | Explicitly prohibited synthetic file type | Reject under fictional policy |

These examples teach policy reasoning; they do not implement real filtering and no malicious attachment is needed. On an installed authorized isolated PMG lab, inspect rule objects and status, but do not connect it to real mail infrastructure. Test only synthetic messages inside a separately approved mail lab.

## Troubleshooting and review
False positive: review quarantine and policy, not blindly whitelist. Delivery delay: inspect authorized queue and relay status. Open relay: prevent unauthorized forwarding; do not expose a test gateway. PMG does not guarantee detection of every threat. A web UI is not proof mail flow is configured.

## Official references
- [PMG installation and overview](https://proxmox.com/en/products/proxmox-mail-gateway/get-started)
- [PMG documentation](https://pmg.proxmox.com/pmg-docs/index.html)

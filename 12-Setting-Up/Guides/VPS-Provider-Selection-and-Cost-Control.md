# VPS provider selection, provisioning plan and cost control

[Lesson](../07-VPS-Providers.md)

## Provider comparison
On December 13, 2026, official Akamai pricing shows Linode 2 GB, 1 shared vCPU, 50 GB storage, 2 TB transfer, USD 12 monthly; DigitalOcean Basic lists 2 GiB, 1 vCPU, 50 GiB disk, 2,000 GiB transfer, USD 12 monthly. Course DigitalOcean USD 10 differs from verified listing. OneHostCloud website could not be opened; course USD 14.99 not current evidence. Do not assume identical units, hardware, regional availability or performance. DigitalOcean Droplets are Linux-based; Windows server support/license is provider and product specific. Read actual region quote and tax.

## Selection checklist
Workload purpose, authorized use, supported OS, CPU type, RAM, disk and IOPS, transfer and overage, network latency and region, IPv4/IPv6, backup costs, availability/support, billing and termination. Choose based on documented requirement rather than cheapest headline. For a learner already using WSL and hosted application services, an extra paid server is unnecessary for this section.

## Optional lab D — cost worksheet
Illustrative inputs (not quotes): compute USD 12/month, backups USD 3, storage USD 2, transfer overage USD 0, tax USD 0. Total USD 17/month; annualized USD 204 if unchanged. Hourly billing may have a cap; calculate using provider rules, not a universal 730-hour assumption. Price may depend on region and currency; taxes and exchange/payment fees extra where applicable. A powered-off Droplet can remain billed; destroy is irreversible and not the same as shutdown. Check independently billed snapshots, volumes, IPs, load balancers and other services. Review invoice after termination. Do not destroy existing services.

## Optional lab E — paper-only provision and secure baseline
1. Specify permitted workload and exact budget; review provider acceptable-use policy and written consent for security research. DigitalOcean AUP requires prior written consent for security/malware research using its services.
2. Plan a supported Linux image, region and minimal adequate resources. Review plan, taxes and extras before purchase. No signup or provisioning in this lab.
3. Plan account MFA, dedicated nonshared identity and SSH public key; keep private key local. Verify host fingerprint through provider console/trusted source before connecting. Use administrator console recovery if access fails; never bypass verification.
4. Restrict inbound traffic to necessary services and approved source addresses; use least privilege, review OS patches, monitor logs and backup independent copies. Do not blindly disable password authentication before verifying an alternative approved access and recovery method.
5. For an existing owned authorized server only, read OS and resource state using cat /etc/os-release, free -h, df -h and ss -lnt. ss lists local listening TCP sockets; it does not test Internet exposure. No actual remote command performed.
6. Plan independent recovery test and controlled removal of disposable resource after preserving required data. Check remaining billable resources, not just instance power state.

## Troubleshooting
Connection refused: verify approved address, service and firewall via console; do not scan unrelated addresses. High CPU: examine workload and resource limits. Low disk: verify growth and logs before deletion. Unexpected bill: inspect active and powered-off instances, retained backups and add-ons. Provider terms unclear: stop before testing. Never buy or enable resources without explicit approval.

## References — checked December 13, 2026
- [NIST IaaS definition](https://csrc.nist.gov/glossary/term/Infrastructure_as_a_Service)
- [Akamai Cloud CPU pricing](https://www.akamai.com/cloud/pricing/cpu)
- [DigitalOcean Droplet pricing](https://www.digitalocean.com/pricing/droplets)
- [DigitalOcean pricing details](https://docs.digitalocean.com/products/droplets/details/pricing/)
- [DigitalOcean security baseline](https://www.digitalocean.com/security/security-best-practices-guide-droplet)
- [Recommended Droplet setup](https://docs.digitalocean.com/products/droplets/getting-started/recommended-droplet-setup/)
- [DigitalOcean acceptable use policy](https://www.digitalocean.com/legal/acceptable-use-policy)
- [DigitalOcean billing support](https://docs.digitalocean.com/support/i-dont-recognize-a-charge-on-my-invoice/)
- [OneHostCloud source-listed website](https://onehostcloud.hosting/) — direct retrieval failed; current pricing not verified.

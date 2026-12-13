# 07 — VPS Providers

Module 12 | Section 7/22 | December 13, 2026

[Module index](README.md) · [Cloud architecture](Guides/VPS-Architecture-and-Service-Types.md) · [All twelve workloads](Guides/VPS-Workloads-and-Local-Labs.md) · [Provider comparison and costs](Guides/VPS-Provider-Selection-and-Cost-Control.md) · [Commands](Tools/07-VPS-Commands.md) · [Visual atlas](Assets/07-VPS-Providers.svg) · [Offline tools](Assets/07-VPS-Providers-Interactive.html)

## Objectives
Explain VPS, VDS, IaaS, isolation, resource allocation, shared hosting and dedicated servers; distinguish the twelve source workloads, compare provider offers and understand customer responsibilities. No graded task or question in supplied section.

## Architecture
VPS = Virtual Private Server: virtual server on provider infrastructure. A VM has virtual CPU, memory, disks and network interface; hypervisor schedules and mediates access to physical resources. Some VPS products are container-based rather than full VMs; inspect the contract. VDS = Virtual Dedicated Server, often a synonym or marketing label for more dedicated allocation; not a universal guarantee of exclusive hardware. IaaS = Infrastructure as a Service: customer manages OS and applications while provider manages underlying infrastructure. The source's unrestricted-management claim needs qualification: supported images, quotas, licensing, hypervisor capabilities, terms and network restrictions still apply. Isolation is not absolute; noisy neighbors, outages and shared hardware can affect guests.

| Model | Control | Resource sharing |
|---|---|---|
| Shared hosting | Usually application/account settings | OS and hardware shared |
| VPS | Usually guest OS and applications | Physical host shared, virtual allocation |
| Dedicated server | Usually entire rented machine OS | Physical machine reserved |
| PaaS (supplemental) | Application deployment/configuration | Platform/OS managed by provider |

## Workloads in supplied lesson
Web server; LAMP/XAMPP stack; mail server; DNS server; development server; proxy server; test server; code repository; penetration testing; VPN; gaming server; C2 server. All explained individually in companion guide. The C2 term describes command-and-control communications, including malicious remote control; study defensive detection and fictional event records only, not deployment. Security testing requires both asset-owner authorization and applicable provider consent. DigitalOcean AUP requires prior written consent for security or malware research on or using its services. VPS rental does not authorize testing other systems.

## Source price table (historical)
| Provider | USD/mo | RAM | CPU | Storage | Transfer |
|---|---:|---|---|---|---|
| Linode | 12 | 2 GB | 1 | 50 GB | 2 TB |
| DigitalOcean | 10 | 2 GB | 1 | 50 GB | 2 TB |
| OneHostCloud | 14.99 | 2 GB | 1 | 50 GB | 2 TB |

## Independently checked on December 13, 2026
| Provider | Published base monthly price USD | Memory | CPU | Storage | Transfer |
|---|---:|---|---|---|---|
| Akamai / Linode shared CPU | 12 | 2 GB | 1 shared vCPU | 50 GB | 2 TB |
| DigitalOcean Basic | 12 | 2 GiB | 1 shared vCPU | 50 GiB | 2,000 GiB |
| OneHostCloud | Unverified | Unverified | Unverified | Unverified | Unverified |

Provider units preserved, not assumed equivalent. GB and GiB differ; bandwidth rate and monthly transfer allowance differ. Plans, regions and taxes vary. The course's claim Windows can cost twice as much on some providers is illustrative, not a general rule; Windows licensing can add charges, and some providers offer Linux images only for a particular product. Check actual available OS and license. DigitalOcean Droplets are Linux-based.

## Operating a VPS
Choose region, image, resources, estimated total cost, permitted purpose, backup/restore policy and access controls. Use strong account authentication, supported OS, verified SSH host identity, public-key access, least privilege, narrowly scoped firewall, patching, logs and independent backup. Do not expose unnecessary services. Stop billing only according to provider resource lifecycle rules: a powered-off Droplet can still incur charges. Snapshots, volumes and other resources may persist separately. Do not delete valuable infrastructure for practice.

## Status
No purchase, signup, provision, remote connection, security test or host modification performed. Optional local examples and planning exercises documented only. +10 displayed, earned XP unverified. Next actual Section 8/22.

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

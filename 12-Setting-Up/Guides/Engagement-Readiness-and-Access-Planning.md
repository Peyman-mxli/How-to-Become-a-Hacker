# Engagement Readiness and Access Planning

[Lesson](../01-Introduction.md)

## Objective and prerequisites

Use this guide to plan a fictional authorized assessment without connecting to a customer or deploying infrastructure. You need a text editor and an understanding of IP addresses, SSH, VPNs and operating systems. No paid service is necessary. Distinguish facts from assumptions and get explicit approval for the actual environment before using it.

## Vocabulary

| Term | Meaning and why it matters |
|---|---|
| Scope | Assets and actions explicitly permitted; prevents unintended testing |
| ROE | Operational constraints such as times, limits, contacts and emergency stop |
| Vantage point | Network position from which observations are made |
| Egress | Outbound connectivity; may be blocked even if internal access exists |
| Ingress | Inbound connectivity; access requires approved controls |
| Allowlist | Permitted identities/addresses or resources; not a complete authentication mechanism |
| SSH | Encrypted remote shell with host identity and user authentication |
| VPN | Authenticated private-network connectivity; not permission to test |
| VPS | Provider-hosted virtual server; additional operational ownership |
| VM image | Guest OS and filesystem/configuration representation |
| Offline bundle | Reviewed, approved resources prepared for limited connectivity |
| Change control | Approval and recording of changes to a controlled environment |

## Access decision matrix

| Situation | Candidate approach | Questions to resolve before choosing |
|---|---|---|
| Remote external review | Existing approved workstation | Which public assets and source addresses are allowed? |
| Remote internal review | Customer VPN or managed workstation | Which ranges, identities and routes are permitted? |
| No approved outbound internet | Reviewed offline resources | Who transfers/verifies packages, and how are updates approved? |
| Customer image required | Reviewed Linux/Windows image | Who owns patching, credentials, network configuration and disposal? |
| On-site with restricted connectivity | Prepared local VMs | Is physical device use permitted? Are local storage and encryption acceptable? |
| Dedicated equipment required | Client-approved shipped device | Who inventories it, protects it and retrieves it? |

Select the least complex architecture that satisfies the scope. Do not create external listeners, unauthorized tunnels or unapproved routes. A VPN connection should be limited to intended networks, with host key/certificate checks and managed access. IP allowlisting restricts sources but does not identify an individual. Do not assume a reachable service is in scope.

## Optional practice A — Draft a fictional readiness plan

Use a fictional organization and placeholder asset labels rather than real domains or IP addresses. No live operations. Expected deliverable: one page of decisions, owners and open issues.

1. Define two approved assets (Public-Web-Training and Internal-Training-VM); explicitly exclude all other assets.
2. Define purpose (read-only training validation), approved hours, contact and emergency stop.
3. Select Linux or Windows for each permitted task based on compatibility. Record uncertainty.
4. Choose the connection model (fictional client VPN or managed workstation); document authentication, network routes and how access is revoked. Do not configure it.
5. Record package sources, expected versions, license and offline needs.
6. Define a readiness gate: scope confirmed, approved image reviewed, access tested by authorized personnel, storage adequate, reporting method accepted, recovery and disposal plan ready.
7. Assign ownership for every unresolved item and record approval status.

Example result: Scope documented = Yes; client approval = Pending; offline resources = Planned; authorized access = Not tested. Overall readiness remains Pending. A filled checklist does not establish actual permission or functionality.

## Troubleshooting as a planning discipline

| Symptom | Possible layer | Safe next action |
|---|---|---|
| Host reachable but application unavailable | Service, port or access policy | Consult approved owner; check intended endpoint only |
| DNS fails | Resolver, policy, name or routing | Record error and contact owner; do not bypass controls |
| VPN connects but scope unavailable | Route/access restriction | Review intended routes with administrator |
| Tool unavailable offline | Missing approved dependency | Use approved offline bundle or reschedule |
| Customer asks for different access | Scope/architecture change | Update written approval and data-handling plan |
| Storage or memory constrained | Resource allocation | Reduce unnecessary workloads; avoid unapproved purchases |

## Self-check and answers

- Does remote automatically mean external? No; delivery location and vantage point are independent.
- Does VPN access authorize all reachable hosts? No; only the agreed scope authorizes activity.
- Is a VPS always needed? No; existing approved local or customer systems may suffice.
- Why include stop conditions? To contain unintended impact and define escalation.
- Why plan removal? Credentials, customer data and temporary access should be revoked or disposed of according to agreement.

## Research references
Checked December 11, 2026:
- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): assessment planning and technical testing.
- [NIST Rules of Engagement glossary](https://csrc.nist.gov/glossary/term/rules_of_engagement): authorization and constraints established before testing.
- [Microsoft — Comparing WSL versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions): WSL 2 uses a Linux kernel in a managed lightweight VM.
- [Docker — What is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/): container and image fundamentals.
- [OpenVPN — Access Server overview](https://openvpn.net/as-docs/installation-overview/): example of managed private-network access; product-specific pricing and deployment requirements not assessed.
- [HTB Setting Up](https://academy.hackthebox.com/course/preview/setting-up): course entry point; actual learner-supplied Section 1 is the source for this lesson.

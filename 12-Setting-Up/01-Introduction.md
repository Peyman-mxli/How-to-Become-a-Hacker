# 01 — Introduction

Module 12: Setting Up | Section 1/22 | December 11, 2026

[Module index](README.md) · [Engagement readiness guide](Guides/Engagement-Readiness-and-Access-Planning.md) · [Reproducible workspace guide](Guides/Reproducible-Lab-Workspace-and-Efficiency.md) · [Command reference](Tools/01-Environment-Readiness-Commands.md) · [Visual atlas](Assets/01-Setup-Foundations.svg) · [Offline planning tools](Assets/01-Setup-Foundations-Interactive.html)

## Learning objectives

Explain why environment preparation precedes authorized security testing; distinguish external and internal assessments, remote and on-site delivery; compare deployment choices; organize a reproducible, resource-conscious workspace and plan migration. The supplied introduction is conceptual. No mandatory command, question or lab appears.

## 1. Why preparation matters

A testing engagement is an authorized project with a defined goal, timeframe, systems and allowed methods. Infrastructure is the hardware, operating systems, network, storage and services on which work depends. Configuration determines how those components behave. A dependency is a supporting component required by a tool. Downtime is time when the workspace cannot perform its intended work. Efficiency means completing appropriate work reliably with less avoidable delay, not collecting the largest number of tools.

The source introduces a fictional customer commissioning external and internal tests and offering systems for preparation. This is a planning scenario, not an authorization to access any actual company. Agree on requirements before preparing images or connecting. Establish the rules of engagement (ROE): permitted systems, excluded systems, testing windows, allowed methods, contact and stop procedures, evidence handling and cleanup. NIST SP 800-115 supports planning testing activities; the ROE defines constraints and granted authority.

## 2. Testing stages and situations

The source emphasizes that testing environments vary by scope and delivery. A supplemental high-level lifecycle is planning and authorization → preparation → approved validation → assessment → reporting → cleanup and handoff. The specific methodology belongs to the agreed project. No activity outside scope becomes permitted because a tool can reach a host.

External assessment examines approved services from an outside perspective. Internal assessment examines approved resources from an authorized internal vantage point. These differ in access and perspective, not in whether they need authorization. Remote delivery concerns where the tester works; internal/external concerns the assessment vantage point. A remote internal assessment and an on-site external assessment are both possible.

| Access choice in the source | Meaning | Benefits and constraints |
|---|---|---|
| Client-provided internal host | Approved workstation or VM within customer infrastructure | Known internal vantage; may be restricted by software policy, egress or hardware |
| VPS resource server | Rented virtual server for approved resources | Convenient centralized access; cost, isolation, supply-chain and data-handling obligations; not mandatory |
| Preconfigured device shipped to customer | Dedicated equipment delivered for approved connection | Consistent tooling; shipping, physical security, asset inventory and return plan |
| Custom VM hosted by client | Client hosts agreed virtual image | Reproducible environment; compatibility, resource allocation, approved connectivity and maintenance |
| Client-hosted image with SSH access | Approved remote shell to an assigned system | Client retains control; source-IP allowlisting alone is not identity verification; use authenticated access |
| Client VPN with local VMs | Approved encrypted network connection from tester workstation | Flexible tooling; route overlap, DNS and scope restrictions require validation |
| On-site Linux and Windows VMs | Local, prepared guests on supported hardware | Useful without dependable internet; requires updates, storage, RAM, authorization and licensing |

A VPS is a virtual server rented from a provider, not automatically a VPN or a VM on your laptop. A VPN provides an authenticated network connection; it does not grant permission to assess every reachable system. SSH is a remote-login protocol; a VM is a virtual computer running an operating system. OpenVPN is one possible VPN implementation; a connection initiated by a customer-hosted image must be explicitly approved and managed, not an undisclosed tunnel. Restrict approved access to the agreed use; do not establish remote infrastructure for this introductory lesson. The source mentions internet-connected internal hosts, but internet access is not guaranteed. Plan approved offline resources when it is unavailable.

## 3. Operating-system selection

Linux and Windows can complement each other. Linux supports many Unix-oriented command-line tools and package workflows; Windows supports native administration tools and Windows-specific environments such as Active Directory management, when available and authorized. Do not assume every tool is compatible or every AD cmdlet is installed. A full VM has its own guest OS; WSL 2 runs a Linux kernel in a lightweight managed VM integrated with Windows. It is useful for learning but not automatically equivalent to an independently isolated lab VM. Containers generally share the host kernel (or a managed Linux VM kernel on some desktop platforms), so do not assume VM-equivalent isolation.

## 4. Setup and efficiency

A prebuilt environment is a reviewed baseline with an intentional set of packages, configuration, versions and checks. Record tool purpose, supported OS, source, version, dependencies, verification procedure, maintenance status and license. Install only what is needed; an oversized environment increases update burden, disk use, conflicts and attack surface. Avoid spending the initial assessment days rebuilding known tools. Still expect approved changes when a project genuinely needs them.

Suggested supplemental lifecycle: inventory → select minimal baseline → verify sources → configure in isolated environment → test → document versions → save recovery point → review updates → retire obsolete items. A snapshot can assist rollback, but is not a substitute for an independently recoverable backup. Changes must be tested, not merely installed. Pin versions where reproducibility matters while maintaining a deliberate security update process.

Migration is moving from an old environment to a replacement. Account for project files, settings, dependency versions, permissions, licenses and backups. Test restoration and compatibility before retiring the old system. Measure whether the change actually reduces failures or time; a new tool is not automatically more efficient.

## 5. Professional judgment

Choose local tools first when sufficient; rented infrastructure adds obligations and expense. No purchase, system installation, network change, customer connection or VM creation is required here. Supplemental optional practice in the guides uses planning and read-only inventory on owned systems. Avoid putting live keys, VPN profiles, real customer data or credentials in public notes.

## HTB progress

Actual learner interface: Section 1 of 22, +10 displayed, Mark Complete & Next available. No graded questions or required practical. Displayed XP is not evidence of awarded XP. Next: actual Section 2/22. Additional practice remains in GitHub only; no learner execution observed.

## Research references
Checked December 11, 2026:
- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): assessment planning and technical testing.
- [NIST Rules of Engagement glossary](https://csrc.nist.gov/glossary/term/rules_of_engagement): authorization and constraints established before testing.
- [Microsoft — Comparing WSL versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions): WSL 2 uses a Linux kernel in a managed lightweight VM.
- [Docker — What is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/): container and image fundamentals.
- [OpenVPN — Access Server overview](https://openvpn.net/as-docs/installation-overview/): example of managed private-network access; product-specific pricing and deployment requirements not assessed.
- [HTB Setting Up](https://academy.hackthebox.com/course/preview/setting-up): course entry point; actual learner-supplied Section 1 is the source for this lesson.

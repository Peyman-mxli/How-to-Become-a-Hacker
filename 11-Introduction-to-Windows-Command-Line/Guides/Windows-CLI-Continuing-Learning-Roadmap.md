# Windows CLI Continuing Learning Roadmap

[Final lesson](../23-Beyond-this-Module.md)

## Start with a baseline

Proficiency is the ability to explain why a command is appropriate, interpret its results, recognize errors and validate changes. It is not the number of commands memorized. Use a separate low-risk learning environment and keep a dated record of the shell, versions, scope, commands, output interpretation and limitations. Never store live passwords, tokens or personal account inventories in a public repository.

## Staged progression

| Stage | Focus | Deliverable |
|---|---|---|
| 1 | Revisit navigation, help, providers and object pipelines | Explain a local fixture's files and attributes |
| 2 | Windows services, networking, logs, identity | Read-only system health checklist and anonymized evidence |
| 3 | Functions, manifests and validation | Tested benign module with help and explicit exports |
| 4 | Setting Up | Reproducible isolated VM plan with backups and resource inventory |
| 5 | AD refresh | Diagram domain, OUs, users, groups and policy relationships; no repeat of completed module |
| 6 | Guided authorized challenges | Private learning record and remediation summary where publishing rules permit |

### Free-first approach

Use the current PowerShell installation, existing local environment and official Microsoft Learn resources. An owned VM is optional; do not create a paid VPS or buy a subscription solely to follow this guide. Inspect HTB account unlock status and current machine access. Starting Point contains both free and premium content. If the proposed module is not available, select a free equivalent with the learner rather than misrepresent access.

### HTB and independent resources

Source recommendations:
- [Setting Up](https://academy.hackthebox.com/course/preview/setting-up): preparation and environment engineering.
- [Introduction to Active Directory](https://academy.hackthebox.com/course/preview/introduction-to-active-directory): directory architecture and administration.
- [Intro to Red Team](https://app.hackthebox.com/tracks/Intro-to-Red-Team), [Starting Point](https://app.hackthebox.com/starting-point): approved lab tracks.
- [Blue](https://www.youtube.com/watch?v=YRsfX6DW10E&t=38s), [Support](https://app.hackthebox.com/machines/Support), [Return](https://0xdf.gitlab.io/2022/05/05/htb-return.html): historical lab references, access/retirement status not checked.
- [IppSec](https://ippsec.rocks/) and [0xdf](https://0xdf.gitlab.io/tags.html#active-directory): find discussions of relevant concepts; use authorized targets and respect content restrictions.
- [APT's Love PowerShell, You Should Too](https://youtu.be/GhfiNTsxqxA), [PowerShell For Pentesting](https://youtu.be/jU1Pz641zjM), [PowerShell & Under The Wire](https://youtu.be/864S16g_SQs): source-provided historical videos; watch for administration/defensive lessons, not operational bypass recipes.
- [Black Hills Information Security PowerShell articles](https://www.blackhillsinfosec.com/?s=Powershell), [SANS introductory article](https://www.sans.org/blog/getting-started-with-powershell/), [SANS webcast](https://www.sans.org/webcasts/powershell-pentesting-108305/): source reading links, individual availability and contents not audited.
- [Microsoft Learn](https://learn.microsoft.com/en-us/training/paths/get-started-windows-powershell/), [scripting](https://learn.microsoft.com/en-us/training/paths/create-modify-script-use-windows-powershell/), [UnderTheWire](https://underthewire.org/about): independently identified official or project-operated follow-on resources.

### Study from a case report

Record the question being investigated, prerequisites, why a behavior matters, observed evidence, alternative explanations, and proposed mitigation. Do not reproduce copyrighted lessons or publish private challenge answers. Verify the platform's current publishing terms before sharing.

## Self-assessment

1. Can I identify the shell and its version before using syntax? Why? Aliases and available cmdlets differ.
2. Can I distinguish permission denied from missing resource? Check errors and current authorization; do not bypass controls.
3. Can I explain what a hash proves? A digest identifies content; authenticity requires a trusted comparison or signature.
4. Can I explain why a count of failed logons is insufficient? Time, target identity, source and context determine whether a burst is suspicious.
5. Can I prove a module is ready? Manifest checks, exported commands, help, actual behavior and negative tests are distinct.
6. Is a completed lesson equivalent to mastery? No. Repeat benign exercises and demonstrate understanding.

## References and verification
- [HTB Setting Up](https://academy.hackthebox.com/course/preview/setting-up) — official preview checked December 11, 2026; covers organization, virtualization, Windows/Linux VMs, containers, backup, server hardening and isolation. Current preview lists 22 sections; learner access and eventual section count must be checked in their interface.
- [HTB Introduction to Active Directory](https://academy.hackthebox.com/course/preview/introduction-to-active-directory) — source recommendation; already studied as portfolio Module 10.
- [Starting Point](https://app.hackthebox.com/starting-point) and [official Starting Point help](https://help.hackthebox.com/en/articles/6007919-introduction-to-starting-point) — help checked; free and premium machines coexist.
- [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines) — checked; verify that publication is permitted before sharing any challenge-specific solutions.
- [Microsoft Learn Windows PowerShell learning path](https://learn.microsoft.com/en-us/training/paths/get-started-windows-powershell/) and [scripting path](https://learn.microsoft.com/en-us/training/paths/create-modify-script-use-windows-powershell/) — checked for relevant structured follow-on study.
- [IppSec search](https://ippsec.rocks/) — checked; searchable video index.
- [UnderTheWire](https://underthewire.org/about) — checked; PowerShell-oriented wargames.

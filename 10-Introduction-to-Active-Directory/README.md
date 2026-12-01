# 10 — Introduction to Active Directory

[Official course](https://academy.hackthebox.com/course/preview/introduction-to-active-directory) · [Root README](../README.md) · [Study workflow](../STUDY-WORKFLOW.md)

16 sections | Started December 1, 2026. Course access tier not independently verified; learner supplied Section 1. Free tools only.

| Section | Status |
|---|---|
| [01 — Why Active Directory?](01-Why-Active-Directory.md) | Documented; no mandatory questions |
| [02 — Active Directory Research Over the Years](02-AD-Research-Over-the-Years.md) | Documented; no mandatory questions |
| [03 — Active Directory Structure](03-Active-Directory-Structure.md) | Documented; three source-supported answers supplied privately, acceptance pending |
| [04 — Active Directory Terminology](04-Active-Directory-Terminology.md) | Documented; five source-supported answers supplied privately, acceptance pending |
| 05–16 | Pending actual supplied lesson titles |

## Visual library and references

- [12 framed diagrams](Assets/01-AD-Foundations.svg)
- [4 offline interactive views](Assets/01-AD-Interactive.html)
- [Architecture primer](Guides/AD-Architecture-Primer.md)
- [History and identity](Guides/AD-History-and-Identity.md)
- [Defense in depth](Guides/AD-Defense-in-Depth.md)
- [Read-only commands](Tools/01-AD-Identity-and-Discovery.md)

Historical source estimates attributed, not current verified market data. No installations or lab execution required. Section 1 checkpoint: next Section 2.

**Module 10 Section 2 checkpoint — December 1, 2026:** Active Directory Research Over the Years documented: 25 historical milestones from 2013–2021, credited researchers, tool families, Kerberos and preauthentication, delegation/RBCD, key trust, DCSync versus DCShadow, ACLs, trust and name-resolution risks, distinct Printer Bug and PrintNightmare, Zerologon/noPac, defensive controls, original research reference links and optional read-only audit example. Selected search results from SpecterOps, CERT-EU, Microsoft and NetExec corroborated specific topics; other supplied sources retained as further reading, release dates/support status not exhaustively verified. Three new guides/references (7 total), eleven framed SVG panels (23 total), three offline views (7 total). Portfolio 155 sections studied, 151 full lessons plus two assessment records. Eight modules/130 sections platform-confirmed; Module 08 Getting Started still lacks separate completion evidence. No mandatory questions, installation, live enumeration, exploitation, command execution or project changes. Six new files retrieved and exact content verified; offline rendering not independently tested. Next: Mark Complete & Next and provide actual Section 3.

Section 2: [Kerberos research](Guides/AD-Kerberos-Security-Research.md), [replication, ACLs and trusts](Guides/AD-Replication-ACL-and-Trust-Risks.md), [research tools](Tools/02-AD-Research-Tools.md), [11 framed panels](Assets/02-AD-Research.svg), [3 offline views](Assets/02-AD-Research-Interactive.html).

**Module 10 Section 3 checkpoint — December 1, 2026:** Active Directory Structure documented from learner-supplied source: ten directory visibility categories, forest/tree/domain/child-domain/OU/object logical structure, original ADMIN example, CN containers versus OUs, DN example, authentication versus authorization, parent-child and tree-root trusts, nontransitive external versus transitive forest trusts, exact conceptual two-forest scenario with cross-child authentication constraints, optional authorized read-only command reference and independent project comparisons. Three mandatory questions (+60 displayed XP) answered directly from supplied text in chat; platform acceptance unverified. Microsoft logical model, default containers, OU design, authentication and trust attribute sources retrieved. HTB preview and publication guidelines checked; Tier 0 eligibility not established, so public lesson includes independent conceptual review rather than copied mandatory prompts/solutions. Three new guides/references (10 total), twelve framed SVG panels (35 total), four offline views (11 total). Portfolio 156 sections studied, 152 full lessons plus two assessment records. Eight modules/130 sections platform-confirmed; Module 08 Getting Started lacks separate completion evidence. No lab, install, command execution, trust or project changes. Six new files retrieved and exact content verified; offline rendering/functionality not independently tested. Next: submit answers, Mark Complete & Next and provide Section 4.

Section 3: [Logical structure](Guides/AD-Logical-Structure.md), [trust scope](Guides/AD-Trust-Scope-and-Direction.md), [read-only commands](Tools/03-AD-Structure-Inspection.md), [12 framed panels](Assets/03-AD-Structure.svg), [4 offline views](Assets/03-AD-Structure-Interactive.html).

**Module 10 Section 4 checkpoint — December 1, 2026:** Active Directory Terminology documented from supplied lesson, including all glossary terms, schema/class/instance, forest/tree/container/leaf, GUID/SID/DN/RDN/SAM/UPN, five FSMO roles and role count, GC, RODC, replication, SPN, GPO, ACL/ACE/DACL/SACL, FQDN, deletion/Recycle Bin, SYSVOL, AdminSDHolder/SDProp, dsHeuristics/adminCount, ADUC/ADSI Edit, sIDHistory, NTDS.DIT and legacy MSBROWSE. Microsoft search results corroborate naming, FSMO, RODC PRP, replication, SPN, deleted-object lifetime, DFSR and protected accounts distinctions. Five mandatory answers supplied privately from source; Q4 expected Tombstone corroborated by public walkthrough search, actual Deleted Objects container clarified; acceptance unverified. 100 displayed XP in section, 160 cumulative available in Module 10; not verified earned. Public lesson independent conceptual review, not copied assessment prompts/answer sheet; tier eligibility unverified. Five new guides/references (15 total), 20 framed panels (55 total), five offline views (16 total). Portfolio 157 sections studied, 153 full lessons plus two assessment records. Eight modules/130 sections platform-confirmed; Module 08 Getting Started completion lacks separate evidence. No live commands, installs, domain changes, credential access or project modification. Eight new files retrieved and exact contents verified; browser functionality not independently tested. Next: submit answers, Mark Complete & Next and supply Section 5.

Section 4: [Object identity](Guides/AD-Object-Identity-and-Schema.md), [FSMO and replication](Guides/AD-FSMO-and-Replication.md), [Object recovery](Guides/AD-Object-Recovery.md), [Policy and protected accounts](Guides/AD-Policy-and-Protected-Accounts.md), [read-only commands](Tools/04-AD-Terminology-Inspection.md), [20 framed panels](Assets/04-AD-Terminology.svg), [5 offline views](Assets/04-AD-Terminology-Interactive.html).

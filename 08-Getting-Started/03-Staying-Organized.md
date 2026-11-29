# 03 — Staying Organized

Source: learner-supplied HTB Getting Started Section 3/23; original explanations and supplemental professional examples. Reward +10 displayed, not confirmed earned. No mandatory questions, installations or required practical lab. No learner-side commands executed or local folders created. Use only authorized environments.

![Original framed visual atlas](Assets/03-Staying-Organized.svg)

[Offline workspace explorer and information classification reference](Assets/03-Staying-Organized-Interactive.html). Download and open locally in a browser; no external dependencies. [Visual library](Assets/README.md). Original recreations of educational visuals, not pixel-identical chat exports. Third-party product interface references are official links, not copied screenshots.

## 1. Why organization matters

During authorized client assessments, CTFs (Capture the Flag), HTB machines/labs, courses, bug bounty research, digital forensics, software development or QA, clear accurate documentation helps prevent lost evidence, repeated work, forgotten targets, cross-client contamination and inaccurate reports. Technical knowledge alone is insufficient. Start documenting early.

Lifecycle: define scope (authorized assets and boundaries) -> prepare workspace -> collect commands, output and observations -> preserve/classify/protect/reference evidence -> analyze and validate findings/business risk -> report and retain according to policy. A professional tester should reproduce observations, locate evidence and explain business impact.

## 2. Internal versus external penetration testing

| Characteristic | EPT | IPT |
| --- | --- | --- |
| Full name | External Penetration Test | Internal Penetration Test |
| Starting perspective | Outside organization | Approved internal network access |
| Typical assets | Public websites, exposed APIs/services | Internal servers/apps/workstations |
| Objective | Evaluate external exposure | Evaluate internal exposure and security controls |
| Documentation | Separate EPT workspace | Separate IPT workspace |

Both require explicit scope; publicly accessible is not authorized. Separate workspaces even for the same client. The visual atlas depicts external tester -> approved perimeter, internal tester -> approved internal systems, within distinct perspectives.

## 3. Folder structure

HTB uses fictional Acme Company with two engagements:

```text
Projects/
└── Acme Company/
    ├── EPT/
    │   ├── evidence/
    │   │   ├── credentials/
    │   │   ├── data/
    │   │   └── screenshots/
    │   ├── logs/
    │   ├── scans/
    │   ├── scope/
    │   └── tools/
    └── IPT/
        ├── evidence/
        │   ├── credentials/
        │   ├── data/
        │   └── screenshots/
        ├── logs/
        ├── scans/
        ├── scope/
        └── tools/
```

Projects holds approved engagements; Acme is fictional client; EPT/IPT separate. evidence supports observations/findings; credentials holds restricted references to approved encrypted storage (not plain-text secrets); data minimum necessary collected data; screenshots visual evidence; logs time-stamped activity/output; scans authorized assessment/enumeration results; scope written permission, approved IP/network/asset lists, dates and restrictions; tools approved scripts, versions and configuration references. Folder names do not provide security. Use access controls, encryption, retention policy and client-specific separation.

Interactive workspace explorer states (EPT or IPT; folder selection):
| Folder | Purpose | Example filename |
| --- | --- | --- |
| scope | Authorized targets, restrictions, dates and written permission. | rules-of-engagement.md |
| scans | Raw and processed results from authorized tests. | inventory-example.txt |
| logs | Time-stamped activity and command output. | activity-log.md |
| tools | Approved scripts, versions and configuration references. | tool-inventory.md |
| evidence/credentials | Restricted records or vault references; never public plaintext credentials. | restricted-reference.txt |
| evidence/data | Minimum necessary evidence with access controls. | evidence-index.csv |
| evidence/screenshots | Redacted and appropriately classified visual evidence. | EDU-001-sanitized.png |

## 4. Creating folders

Ubuntu WSL2 / Bash example (no installation required; creates fictional local directories if run):
```bash
mkdir -p "$HOME/Projects/Acme Company"/{EPT,IPT}/{evidence/{credentials,data,screenshots},logs,scans,scope,tools}
find "$HOME/Projects/Acme Company" -type d | sort
tree "$HOME/Projects/Acme Company"
```

mkdir creates directories; -p makes missing parents and tolerates existing dirs. $HOME is current home. Quoted path preserves spaces; Bash brace expansion {EPT,IPT}, nested evidence/{credentials,data,screenshots}, and sibling names generate multiple paths; not portable to every shell. find searches under path; -type d selects directories; pipe forwards text; sort orders lines. tree renders hierarchical view if already installed; find is fallback, no installation required. Run in a dedicated private example workspace, not public GitHub or cloud-synced path. Check existing destinations and organizational policy.

PowerShell equivalent:
```powershell
$client = Join-Path $HOME "Projects\Acme Company"
$assessments = @("EPT", "IPT")
$folders = @(
    "evidence\credentials",
    "evidence\data",
    "evidence\screenshots",
    "logs",
    "scans",
    "scope",
    "tools"
)
foreach ($assessment in $assessments) {
    foreach ($folder in $folders) {
        $path = Join-Path $client "$assessment\$folder"
        New-Item -ItemType Directory -Path $path -Force |
            Out-Null
    }
}
tree.com "$HOME\Projects\Acme Company" /A
```

Join-Path combines paths, variables store values, @() array, foreach iterates, New-Item creates items, -ItemType Directory selects directory, -Path destination, -Force tolerates existing directories, Out-Null suppresses standard output, /A ASCII tree characters. No commands run on learner's computer.

## 5. Organizing evidence per host

Personal preference: assessment folders or host/network-based notes; screenshots may be linked from a local notes tool. Example for fictional host aliases:
```text
EPT/
├── scope/
├── logs/
├── tools/
├── targets/
│   ├── web-server-01/
│   │   ├── notes.md
│   │   ├── scans/
│   │   └── screenshots/
│   └── api-server-01/
│       ├── notes.md
│       ├── scans/
│       └── screenshots/
├── findings/
└── reports/
```
Avoid ambiguous screenshot1.png, new-scan.txt, final-final-report.docx. Prefer 2026-11-29_001_web-server_inventory.txt; 2026-11-29_EDU-001_sanitized-evidence.png; 2026-11-29_EPT_report_v1.0.md. Date YYYY-MM-DD, sequence 001, target alias web-server, finding ID EDU-001, version v1.0. Use UTC where appropriate and document time zone; avoid sensitive identifiers in externally shared filenames. Traceability: authorized target web-server-01 -> evidence EVD-001 -> finding EDU-001 -> final report with impact, remediation and retest. A reviewer can locate evidence without searching unrelated files.

## 6. Note-taking tools

| Tool | Primary purpose | Official link |
| --- | --- | --- |
| CherryTree | Hierarchical notes | https://www.giuspen.com/cherrytree/ |
| Visual Studio Code | Markdown, coding and technical documentation | https://code.visualstudio.com/ |
| Evernote | General note organization | https://evernote.com/ |
| Notion | Wiki, database and knowledge base | https://www.notion.so/ |
| GitBook | Structured technical docs | https://www.gitbook.com/ |
| Sublime Text | Lightweight text/code editing | https://www.sublimetext.com/ |
| Notepad++ | Windows text/code editing | https://notepad-plus-plus.org/downloads/ |

Choose based on workflow, local storage, search, hierarchy, export, portability and licensing. Not all are fully open-source or unrestricted free products. Existing VS Code for Markdown/code/Git, GitHub for public sanitized original learning, WSL2/PowerShell for commands are sufficient. No extra installs. Official product links and VS Code [Markdown documentation](https://code.visualstudio.com/docs/languages/markdown) provide interface references; [GitHub Docs](https://docs.github.com/), [Windows Terminal](https://learn.microsoft.com/en-us/windows/terminal/), [WSL](https://learn.microsoft.com/en-us/windows/wsl/). Do not sync real client data to unauthorized clouds, including editor extensions or telemetry integrations; follow local storage requirements. Do not paste private evidence into public GitHub or unapproved services.

## 7. Markdown

Plain-text markup used by .md lesson files. Syntax: # title, ## section, ### topic; **bold**, *italic*, inline backticks for command, hyphen unordered list, 1. ordered list, - [ ] unfinished, - [x] complete, [Label](URL) hyperlink, ![Description](image.svg) image, three backticks fenced code. Fences with language tags enable syntax highlighting.

Source:
```markdown
# Assessment Notes

## Scope

Authorized lab only.

**Status:** In progress

- [x] Prepare workspace
- [ ] Review evidence

`pwd`
```

Rendered equivalent:

# Assessment Notes

## Scope

Authorized lab only.

**Status:** In progress

- [x] Prepare workspace
- [ ] Review evidence

`pwd`

VS Code Ctrl+Shift+V opens preview; Ctrl+K then V opens beside editor. Built-in preview requires no extension. [GitHub Markdown syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax).

## 8. Knowledge base

A reusable personal collection saves repeated research and should contain setup procedures, command/technology guides, checklists, report templates, generic findings library and lessons learned. Capture commands/payload references with authorized context, prerequisites, versions, effects, risk, mitigation and expected versus observed outputs; respect platform publication rules and keep private/restricted material out of public documentation. Academy provides a downloadable module cheat sheet; retain for personal use according to rules.

```text
Knowledge-Base/
├── Linux/
├── Windows/
├── Networking/
├── Web-Security/
├── Cryptography/
├── Tools/
├── Cheat-Sheets/
├── Checklists/
├── Report-Templates/
└── Findings-Library/
```

The existing [learning repository](../README.md) is already a knowledge base. Do not restructure previous modules. Add reusable templates inside current module and preserve existing numbered lesson order.

## 9. Command cheat sheet

| Command | Environment | Purpose |
| --- | --- | --- |
| pwd | Linux | Current directory |
| ls -la | Linux | Detailed list including hidden entries |
| find . -type f | Linux | Find files beneath current dir |
| sha256sum evidence.txt | Linux | SHA-256 digest |
| Get-Location | PowerShell | Current directory |
| Get-ChildItem -Force | PowerShell | List including hidden items |
| Get-FileHash evidence.txt | PowerShell | SHA-256 default digest |
| git status | Git | Working-tree status |
| git diff --cached | Git | Staged content review |

ls lists entries, -l long format, -a includes hidden entries. Output may include permissions, owner/group, size, modification timestamp and filename. find . selects current dir, -type f regular files; -Force includes hidden items where supported. Document purpose, syntax, parameters, expected output, limitations, security implications, versions/prerequisites. Never invent results.

## 10. Activity log and evidence integrity

Example (fictional UTC entries, date 2026-11-29):
| Time | Target | Action | Result | Evidence |
| --- | --- | --- | --- | --- |
| 09:00 | Lab workspace | Confirm scope | Authorized | — |
| 09:05 | Local workspace | Prepare folders | Ready | EVD-001 |
| 09:10 | Test application | Review approved configuration | Recorded | EVD-002 |
| 09:20 | Test application | Review access control | Pending validation | EVD-003 |

Record actual date/time/timezone, target alias, command/action, relevant tool version, observed result, evidence ID and next step. UTC timestamp commands:
```bash
date -u '+%Y-%m-%dT%H:%M:%SZ'
```
```powershell
[DateTime]::UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
```
Illustrative result 2026-11-29T09:00:00Z. -u selects UTC; %Y year, %m month, %d day, %H hour, %M minute, %S second; Z literal UTC designator. PowerShell UtcNow gives UTC and ToString formats it.

For an already existing disposable local evidence file:
```bash
sha256sum evidence.txt > evidence.sha256
sha256sum -c evidence.sha256
```
```powershell
Get-FileHash -Path .\evidence.txt -Algorithm SHA256
```
> redirects output to manifest (overwrites same filename); -c checks digest; -Path selects file, -Algorithm selects SHA256. Protect trusted reference. A hash alone does not prove origin, collection time or truth. Record original collection, ownership, storage, transfer, verification; preserve original, produce separate sanitized derivative, reference both privately. Minimize evidence and obey approved retention; don't delete before obligations permit. No actual commands executed.

## 11. Sensitive information and public Git

Private approved local assessment workspace: credentials/keys, VPN profiles, client evidence, raw scans/logs, internal target data. Public GitHub: original lessons, sanitized fictional examples, original illustrations, empty generic templates, public references. Review/sanitize before publishing. Redaction includes text, metadata, filenames, screenshots and logs; don't rely on reversible overlays. Do not assume a private repository or encrypted file authorizes cloud upload.

Interactive classification reference:
| Item | Decision | Reason |
| --- | --- | --- |
| HTB VPN configuration | Keep private | May contain sensitive configuration or key material. Store in approved private storage. |
| Client passwords or tokens | Keep private | Credentials must not be published. Use approved encrypted storage and access controls. |
| Original CIA triad diagram | Suitable for public documentation | Original educational diagrams may be published if free of confidential information. |
| Screenshot containing student records | Keep private | Contains personal information. An authorized sanitized derivative may be suitable after review. |
| Empty vulnerability report template | Suitable for public documentation | Generic original template without client information may be shared. |
| Restricted assessment answer | Do not publish without permission | Follow platform publication rules, module eligibility and restrictions. |

Illustrative .gitignore (template only; not changing repo's root ignore file):
```gitignore
# Sensitive local configuration
.env
.env.*
*.ovpn
*.key
*.pem
*.p12

# Private assessment information
/private/
/client-data/
/evidence/raw/
/credentials/
/scans/raw/
/logs/raw/
```

Patterns help prevent accidental tracking of matching untracked files, not access controls or encryption. Already tracked files not removed automatically; avoid putting sensitive data inside repository at all. Before committing approved learning material:
```bash
git status
git diff --cached
```
Review staged data. If real secrets committed, promptly revoke/rotate, notify authorized owner and follow approved incident and history-remediation steps. Git history, caches and clones can persist. [Git ignore](https://git-scm.com/docs/gitignore), [Git status](https://git-scm.com/docs/git-status), [Git diff](https://git-scm.com/docs/git-diff).

## 12. Findings database

Local spreadsheet/database/Markdown. Reusable generic title, category, affected asset, description, evidence reference, impact, severity, remediation, references, status, retest result, unique ID. Reuse wording only after validation and adaptation to authorized environment. Severity is contextual, not presumed. Distinguish suspected, confirmed, fixed, accepted. Never invent proof.
| ID | Generic finding | Potential impact | Generic remediation |
| --- | --- | --- | --- |
| EDU-001 | Missing record-level authorization | Unauthorized information access | Server-side ownership and roles |
| EDU-002 | Excessive service exposure | Increased attack surface | Disable unnecessary services and restrict access |
| EDU-003 | Insufficient security logging | Delayed incident detection | Record and protect security events |
| EDU-004 | Untested database recovery | Extended disruption | Perform and document restoration tests |

No actual vulnerabilities asserted. [Generic findings CSV](Templates/03-Generic-Findings.csv) is safe fictional data, not a finding report.

## 13. Professional report

Executive summary for decision-makers; technical details for remediation owners. Sections: executive summary, scope and limitations, methodology, findings overview, technical findings/evidence, remediation recommendations, retest and conclusion. State facts vs assumptions, limitations, contextual priority and actual validation. [Report template](Templates/03-Assessment-Report.md), [workspace/log/evidence/checklist template](Templates/03-Assessment-Workspace.md).

## 14. Project applications and next step

UniTrack: approved Flask staging, synthetic access-control tests, validated weaknesses only, Flask/database remediation, repeat approved tests, sanitize notes. ProTrack-MX: approved React/Supabase staging, synthetic RLS and authorization tests, validate access policies, remediation and retest, sanitized explanations. No particular vulnerability claimed. Upcoming Nibbles walkthrough provides opportunity to apply the documentation system: separate notes, command references, sanitized evidence, findings. No mandatory questions; select Mark Complete & Next and supply Section 4. No platform completion claimed.

## References and guides

- [HTB Getting Started](https://academy.hackthebox.com/course/preview/getting-started)
- [Workspace organization](Guides/Assessment-Workspace-Organization.md)
- [Markdown and knowledge base](Guides/Markdown-and-Knowledge-Base.md)
- [Activity logs and evidence](Guides/Activity-Logs-and-Evidence.md)
- [Safe public documentation](Guides/Safe-Public-Documentation.md)
- [Findings databases and reports](Guides/Findings-Databases-and-Reports.md)
- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final)

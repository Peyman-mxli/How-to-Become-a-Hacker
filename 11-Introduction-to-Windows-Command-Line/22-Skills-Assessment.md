# 22 — Skills Assessment: Windows Command Line

Module 11 | Section 22/23 | December 11, 2026

[Module index](README.md) · [Local evidence guide](Guides/Windows-CLI-Assessment-Local-Evidence.md) · [Identity and event analysis](Guides/Windows-CLI-Assessment-Identity-and-Event-Analysis.md) · [Command reference](Tools/22-Skills-Assessment-Commands.md) · [Visual panels](Assets/22-Skills-Assessment.svg) · [Offline learning](Assets/22-Skills-Assessment-Interactive.html)

## Assessment scope and status

The supplied assessment has eleven graded questions worth 30 XP each (330 available). It revisits remote authentication, file inspection, host identification, hidden attributes, recursive searches, local accounts, registered owner metadata, PowerShell modules, domain directory queries, process sorting and failed-logon analysis. The lab uses assigned accounts and a staged credential dependency. Only the authorized training environment may be accessed; never reuse training secrets elsewhere. Public notes intentionally exclude assessment answers, exact lab identities, target addresses, credentials, flag file paths specific to the challenge and copied assessment text.

Matching historical walkthroughs were found and all eleven candidate answers supplied privately at the learner's explicit request. Some answers were independently corroborated by community posts; capitalization of one given name varies across reports. Historical answers are not live verification, and a new target may differ. Target not spawned in supplied screen; no login, command, flag retrieval, answer submission or platform acceptance observed for this assessment. Official documentation supports command semantics, not exact flags.

## Competency map

| Challenge | Skill | Evidence to establish | Common error |
|---|---|---|---|
| 1 | Authorized SSH and banner interpretation | Distinguish successful login and banner text | Treating banner alone as proof of identity |
| 2 | Reading a designated file | Read exact assigned file under current profile | Wrong user or relative path |
| 3 | Host identification | Actual hostname | Confusing hostname with domain or username |
| 4 | Hidden-file counting | Count files with Hidden attribute, not directories | Counting all entries or recursing unnecessarily |
| 5 | Scoped file discovery | Inspect designated benign training files | Assuming nonempty file always contains required content |
| 6 | Local account inventory | Exact exclusions and object count | Counting domain principals or groups |
| 7 | Windows registration metadata | RegisteredOwner value | Confusing registered owner with NTFS owner |
| 8 | Module discovery on assigned system | Identify loaded module and reviewed public command | Treating discoverable module as loaded; importing unknown code |
| 9 | AD attribute query | Exact surname equality, projected given name | Confusing Name, SamAccountName and GivenName |
| 10 | Native process output sorting | Descending image name, exact executable suffix | Sorting PID or using PowerShell alias sort instead of native sort |
| 11 | Failed-logon triage | Target account and closely spaced timestamps | Counting total failures without time correlation |

## Evidence methodology

Confirm scope and shell before work. The SSH client runs on the initiating system; commands after login run on the remote system. Keep the assigned credentials private, use interactive password prompts, verify host identity according to lab instructions and respect access denial. A staged lab credential is not permission to access other users or systems outside the assessment. Do not automate credential guessing or collect passwords from real systems.

For local read-only inspection, distinguish output types: hostname.exe and tasklist.exe produce text; Get-ChildItem returns FileInfo/DirectoryInfo; Get-LocalUser returns local account objects; Get-ItemPropertyValue returns registry value data. Use Select-Object and Where-Object before formatting. Keep queries narrowly scoped to the explicitly approved training resource.

For a hidden attribute, use the file system provider's -Hidden with -File or test the Hidden bit. -Force exposes hidden/system entries but does not bypass permissions. A file length in bytes is a useful filter, not proof of content. Use -LiteralPath to avoid wildcard ambiguity.

For a Windows registered owner, the registry value RegisteredOwner under CurrentVersion is installation metadata, not the current user, file owner or proof of ownership. A local user enumeration counts account objects rather than logged-on sessions. On a DC, AD identities are different from local workstation accounts. Get-ADUser requires appropriate module availability and directory access; select only necessary fields. Use exact equality when an exact attribute is requested.

Native tasklist supports table, list and CSV. Sort actual image-name values, not textual headings. In CMD, sort /R reverses sort order; in PowerShell sort commonly aliases Sort-Object, so explicitly distinguish sort.exe or Sort-Object.

For Event 4625, the failed account is TargetUserName, not SubjectUserName or the event's UserID. Event XML names are clearer than fixed property positions. Filter by log, event ID and appropriate time range; group by target account and examine timestamps, source, logon type and status. Rapid failures suggest possible brute forcing, but misconfigured services and stale passwords can produce similar patterns. Do not perform password attacks to validate a defensive detection.

## Practice and progress

Original supplemental exercises in linked guides use synthetic identities, process records and event timestamps. They are independent of the graded assessment and not required in chat. No actual optional exercise or graded lab execution has been observed. No exact assessment solutions are published. Await learner submission evidence; do not infer earned XP from the answer list. Next section: 23/23, title pending actual material.

## Official references
- [Get-ChildItem (5.1)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-5.1)
- [Get-LocalUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.localaccounts/get-localuser)
- [Get-ItemPropertyValue](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-itempropertyvalue)
- [systeminfo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/systeminfo)
- [tasklist](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist)
- [Get-Command](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-command)
- [Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser)
- [Get-WinEvent (5.1)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-5.1)
- [Event 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625)
- [FilterHashtable](https://learn.microsoft.com/en-us/powershell/scripting/samples/creating-get-winevent-queries-with-filterhashtable)

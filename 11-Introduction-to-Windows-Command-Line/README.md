# 11 — Introduction to Windows Command Line

[Official course](https://academy.hackthebox.com/course/preview/introduction-to-windows-command-line) · [Root README](../README.md) · [Study workflow](../STUDY-WORKFLOW.md)

Started December 1, 2026. 23 sections supplied by learner interface. Free tools only.

| Section | Status |
|---|---|
| [01 — Introduction](01-Introduction.md) | Documented; no questions |
| [02 — Command Prompt Basics](02-Command-Prompt-Basics.md) | Documented; one answer supplied privately, acceptance pending |
| [03 — Getting Help](03-Getting-Help.md) | Documented; three answers supplied privately, acceptance pending |
| [04 — System Navigation](04-System-Navigation.md) | Documented; two answers supplied privately, acceptance pending |
| [05 — Working with Directories and Files - CMD](05-Working-with-Directories-and-Files-CMD.md) | Documented; two answers supplied privately, acceptance pending |
| [06 — Gathering System Information](06-Gathering-System-Information.md) | Documented; one answer located, live hostname pending |
| 07 | Pending actual lesson |
| 08 | Pending actual lesson |
| 09 | Pending actual lesson |
| 10 | Pending actual lesson |
| 11 | Pending actual lesson |
| 12 | Pending actual lesson |
| 13 | Pending actual lesson |
| 14 | Pending actual lesson |
| 15 | Pending actual lesson |
| 16 | Pending actual lesson |
| 17 | Pending actual lesson |
| 18 | Pending actual lesson |
| 19 | Pending actual lesson |
| 20 | Pending actual lesson |
| 21 | Pending actual lesson |
| 22 | Pending actual lesson |
| 23 | Pending actual lesson |

## Visual library and references

- [Eight framed panels](Assets/01-Windows-CLI-Introduction.svg)
- [Three offline views](Assets/01-Windows-CLI-Interactive.html)
- [Shell comparison](Guides/CLI-Shell-Comparison.md)
- [SSH connection guide](Guides/Windows-SSH-Lab-Connection.md)
- [Command reference](Tools/01-CLI-Introduction-Commands.md)

**Module 11 Section 1 checkpoint — December 1, 2026:** Introduction to Windows Command Line begun (actual learner section count 23). Documented both shells, all nine comparison categories with technical clarifications (CMD pipe/macros/scripts, DOS heritage, PowerShell native output and editions/ISE), system administrator to internal red-team scenario, shell switching, process filtering and object inspection, SSH-only authorized lab format, host-key verification versus certificate wording, interactive password and troubleshooting. Microsoft CMD, DOSKEY, PowerShell pipelines/aliases/edition differences and OpenSSH references retrieved. Three guides/references, eight original framed panels, three offline views. Portfolio 170 sections studied, 166 full lessons plus two assessment records; nine modules/146 platform sections confirmed; Module 08 separate completion evidence pending. No mandatory questions, no required lab, no installation, no command execution or project changes. Browser functionality not independently tested. Next: Mark Complete & Next and supply actual Section 2. Free tools only; Module 11 access tier not independently verified.

**Module 11 Section 2 checkpoint — December 2, 2026:** Command Prompt Basics documented: CMD/DOS heritage, graphical overhead caveat, AppLocker scenario and defensive coverage, local/VM console versus remote access, headquarters/branch support criteria, Windows Run/executable access, all named remote technologies, request-response prompt, original DIR totals and entry interpretation, read-only navigation/inspection examples, historical WinRE accessibility-binary integrity risk and mitigation without bypass procedures. Microsoft CMD/DIR/WHERE/CD, WinRM/SSH, WinRE and BitLocker references retrieved. One mandatory answer supplied privately from actual lesson (+30 displayed XP); no SSH connection, commands, acceptance or earned XP verified. Public independent review, no copied assessment prompt/solution or assigned credentials/endpoints because publication eligibility remains unverified. Three new guides/references (6 total), eight original framed panels (16 total), three offline views (6 total). Portfolio 171 sections studied, 167 full lessons plus two assessment records; nine modules/146 platform-confirmed sections; Module 08 completion evidence pending. No installs, lab writes, bypass execution or project changes. Interactive browser functionality not independently tested. Learner now requests bilingual English/Persian teaching in chat; repository and command syntax remain English. This supersedes prior English-only chat preference. Section 1 Persian supplemental examples were explained in chat, not fully backfilled. Next: submit response, Mark Complete & Next, provide actual Section 3.

Section 2: [Local and remote access](Guides/CLI-Local-and-Remote-Access.md), [Recovery integrity](Guides/Windows-Recovery-and-Integrity.md), [Command reference](Tools/02-CMD-Basic-Commands.md), [8 visual panels](Assets/02-CMD-Basics.svg), [3 offline views](Assets/02-CMD-Basics-Interactive.html).

**Module 11 Section 3 checkpoint — December 2, 2026:** Getting Help documented from supplied lesson: HELP catalogue and all ten example commands, TIME syntax/optional alternatives, external-program help, GreenHorn offline scenario, Linux manuals, Microsoft/SS64 resources, CLS versus history, DOSKEY and every listed history key, history export privacy, Ctrl+C versus exit and sample ping interpretation. Three source-supported answers supplied privately (+90 displayed XP; cumulative available question XP 120, not verified earned); four answers located in Module 11. Previous local screenshot verified where.exe CMD path; SSH timed out before authentication, cause and TCP test result unknown. No new lab connection, command execution, installation or project changes. Three new guides/references (9 total), six original framed panels (22 total), two offline views (8 total). Portfolio 172 sections studied, 168 full lessons plus two assessment records; nine modules/146 platform sections confirmed; Module 08 completion evidence pending. Six new files read back and exact content verified, browser behavior not independently tested. Public independent notes omit copied assessment sheet and assigned target/credentials; tier publication eligibility not verified. English/Persian chat; English repository. Next: submit answers, Mark Complete & Next, supply Section 4.

Section 3: [Offline help](Guides/CMD-Offline-Help.md), [History](Guides/CMD-History-and-Interruption.md), [Commands](Tools/03-CMD-Help-Commands.md), [6 panels](Assets/03-CMD-Help.svg), [2 offline views](Assets/03-CMD-Help-Interactive.html).

**Module 11 Section 4 checkpoint — December 2, 2026:** System Navigation documented from supplied lesson: DIR example totals, CWD/CD/CHDIR, drive-root history, absolute/relative paths and source inconsistency corrected explicitly, parent traversal, TREE directory/file output, all named common folders and ACL caveats, CMD versus PowerShell syntax. Microsoft DIR/CD/TREE/path formats/known folders/environment references checked. Two source-supported answers supplied privately (+60 displayed question XP, cumulative 180; additional +15 section reward displayed, not verified earned); six answers located. No target spawned or command execution observed for Section 4. Prior PowerShell DOSKEY missing-space error and empty history output documented; switching to CMD suggested, success not evidenced. SSH timeout unresolved. Three new guides/references (12 total), eight original framed panels (30 total), three offline views (11 total). Portfolio 173 sections studied, 169 full lessons plus two assessment records; nine modules/146 platform sections confirmed; Module 08 completion evidence pending. Six new files read back and exact content verified, browser behavior not independently tested. Public independent notes omit copied assessment sheet and assigned credentials; publication eligibility not verified. English/Persian chat, English repository. Next: submit answers, Mark Complete & Next, provide Section 5.

Section 4: [Path navigation](Guides/Windows-Path-Navigation.md), [Directory inventory](Guides/Windows-Directory-Inventory.md), [Commands](Tools/04-System-Navigation-Commands.md), [8 panels](Assets/04-System-Navigation.svg), [3 offline views](Assets/04-System-Navigation-Interactive.html).

**Module 11 Section 5 checkpoint — December 3, 2026:** Working with Directories and Files - CMD documented from supplied lesson: directory hierarchy/hotel analogy, MD/MKDIR, RD/RMDIR and recursive deletion, MOVE/XCOPY, Robocopy reports and options (including correction that MIR is not privilege escalation and can remove destination-only data), MORE/OPENFILES/TYPE, ECHO/FSUTIL/REN/REPLACE, all I/O operators and conditional execution, DEL/ERASE and attributes, COPY/MOVE verification, source example interpretation and optional isolated training examples. Microsoft official references checked for copying, permissions, redirection and deletion. Two source-supported answers privately supplied (+60 displayed question XP, cumulative 240, plus +15 section reward shown, not verified earned); eight Module 11 answers located. Four new guides/references (16 total), ten original framed panels (40 total), four offline views (15 total). Portfolio 174 sections studied, 170 full lessons plus two assessment records; nine modules/146 platform sections confirmed; Module 08 separate confirmation pending. Seven new files read back and exact contents verified; offline browser behavior not independently tested. No new lab spawned, no actual commands or file operations performed; prior SSH timeout and DOSKEY practice remain unresolved. Public independent documentation omits copied assessment sheet, live credentials and credential-like example strings; publication eligibility not verified. English/Persian chat, English repository. Next: submit answers, Mark Complete & Next, provide actual Section 6.

Section 5: [Directory operations](Guides/CMD-Directory-Operations.md), [Copy and Robocopy](Guides/CMD-Copy-and-Robocopy.md), [File I/O](Guides/CMD-File-IO-and-Lifecycle.md), [Commands](Tools/05-CMD-File-Commands.md), [10 panels](Assets/05-CMD-Files-and-Directories.svg), [4 offline views](Assets/05-CMD-Files-Interactive.html).

**Module 11 Section 6 checkpoint — December 8, 2026:** Gathering System Information documented: four host-information categories and methodology, assumed-breach context, systeminfo/hostname/ver, ipconfig and full configuration, ARP cache interpretation, whoami identity/privileges/groups/all, net user/localgroup/group/helpmsg, net share/view, authorization and defensive monitoring caveats. Microsoft systeminfo, whoami, ipconfig and NET references retrieved; additional command reference links included. One of two mandatory answers located and supplied privately (+60 question XP available, +15 section reward; cumulative available question XP 300, not verified earned). Second answer requires live hostname; target not spawned and no assigned IP shown. Previous SSH timeout remains unresolved. Three new guides/references (19 total), eight original framed panels (48 total), three offline views (18 total). Portfolio 175 sections studied, 171 full lessons plus two assessment records; nine answers located in Module 11, nine platform-confirmed modules/146 sections; Module 08 evidence pending. Six new files verified by exact readback; offline browser behavior not independently tested. No live commands or network activity performed. Public notes omit copied assessment sheet, credentials and assigned endpoints; publication eligibility unverified. English/Persian chat and English repository. Next: submit first answer, spawn authorized target, verify SSH connectivity and run hostname, record actual output before advancing.

Section 6: [System and network](Guides/CMD-System-and-Network-Information.md), [Identity and resources](Guides/CMD-Identity-and-Resources.md), [Commands](Tools/06-System-Information-Commands.md), [8 panels](Assets/06-Host-Enumeration.svg), [3 offline views](Assets/06-Host-Enumeration-Interactive.html).

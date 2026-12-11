# 02 — Organization

Module 12 | Section 2/22 | December 11, 2026

[Module index](README.md) · [Knowledge and credential management](Guides/Assessment-Knowledge-and-Secret-Management.md) · [Logging and evidence](Guides/Cross-Platform-Logging-and-Evidence.md) · [Command reference](Tools/02-Organization-Commands.md) · [Visual panels](Assets/02-Organization.svg) · [Offline tools](Assets/02-Organization-Interactive.html)

## Learning objectives

Organize an assessment workspace; distinguish public resources, confidential evidence and secrets; maintain tools responsibly; record observations and results with reproducible evidence.

## Workspace organization

A heterogeneous network contains different operating systems. The supplied lesson suggests a beginner-friendly OS-first hierarchy and a more specialized hierarchy for experienced teams. Adapted example:

```text
Penetration-Testing/
  Pre-Engagement/
  Linux/
    Information-Gathering/
    Vulnerability-Assessment/
    Exploitation/
    Post-Exploitation/
    Lateral-Movement/
  Windows/
    Information-Gathering/
    Vulnerability-Assessment/
    Exploitation/
    Post-Exploitation/
    Lateral-Movement/
  Reporting/
  Results/
```

Pre-engagement defines authorization; information gathering records approved observations; vulnerability assessment evaluates weaknesses; exploitation, post-exploitation and lateral movement describe impact assessment categories requiring explicit authorization; reporting communicates results and mitigations. These folder labels do not authorize activities. A specialized alternative groups Network-Pentesting (with OS subdivisions), WebApp-Pentesting and Social-Engineering, plus shared preparation and reporting. Social engineering needs explicit separate permission.

Team members need shared naming, role responsibilities, handoffs, access rules and review. Separate restricted raw evidence from working copies and public notes. A misplaced or changed file is a traceability issue.

```bash
tree ..
```

tree displays the directory hierarchy; .. is the parent directory. It may not be installed. Avoid listing sensitive or very large directories; specify an approved root.

## Bookmarks

Bookmarks save URLs, extensions add browser capabilities. Mozilla Sync synchronizes selected data types including bookmarks and supported add-ons using a Mozilla account. Compatibility and selected categories matter; do not assume every setting or extension transfers. Use a distinct learning profile and review extension permissions. Treat synced bookmarks as potentially shared; exclude customer identifiers, private URLs, tokens and confidential resources. Prefer an approved local catalog for restricted information. A separate account does not make uploading customer information permissible.

## Password managers

The source describes complexity, reuse and remembering. Long unpredictable unique passwords reduce guessing and reuse risks. A manager generates and stores credentials in an encrypted vault, reducing memorization burden. It is not risk-free: endpoint compromise, weak master authentication, insecure exports and lost recovery access matter. Use a strong unique master passphrase, MFA where supported, reviewed recovery and controlled sharing. Never publish credentials or test them outside authorized scope.

NIST SP 800-63B-4 requires a 15-character minimum for single-factor passwords in covered systems (eight may be permitted when a password is part of MFA) and disallows mandatory composition rules. Length, uniqueness, rate limiting and compromised-password blocklists matter more than arbitrary symbol requirements. This is verifier guidance, not a universal service policy. The source's NordPass list is a historical risk-awareness reference; guessing-time estimates depend on attack assumptions.

Source-listed vendors: [1Password](https://1password.com/), [LastPass](https://www.lastpass.com/), [Keeper](https://www.keepersecurity.com/), [Bitwarden](https://bitwarden.com/), [Proton Pass](https://proton.me/pass). Proton Pass currently has a free plan; consult current plan comparison for paid features. No comparative audit, account creation or purchase was performed.

## Updates and automation

Record purpose, platform, upstream source, version or commit, dependencies, license, validation and update owner. Review releases, verify provenance, test updates in isolation and retain recovery options. Bash, Python and PowerShell can automate repeatable setup; OS APIs and dependencies still differ. Do not blindly run downloaded scripts. Version control is appropriate for sanitized code, not passwords or unredacted evidence. A cloud drive or Git repository is not an approved vault merely because it is private.

## Five note categories

| Category | Meaning | Practice |
|---|---|---|
| Discovered information | Observations about approved assets | Record context, minimize sensitive information |
| Ideas and processing | Hypotheses and next validation steps | Mark unverified until tested |
| Results | Approved scan and other tool output | Preserve context and restricted originals |
| Logging | Session and command activity | Record time, scope and limitations |
| Screenshots | Visual proof of an observed condition | Preserve original; redact a reviewed derivative |

OSINT is open-source intelligence, not permission to collect private data indiscriminately. Distinguish observations from inference. Keep results according to agreed retention and minimization policies. The source recommends [Notion](https://notion.so/), [Anytype](https://anytype.io/), [Obsidian](https://obsidian.md/), [Xmind](https://www.xmind.net/) and VS Code/Foam for knowledge organization; [Ghostwriter](https://github.com/GhostManager/Ghostwriter) and [PwnDoc](https://github.com/pwndoc/pwndoc) for reporting. These are source-listed resources, not tested installations. A local Markdown file can be enough. Local storage is not immune to synchronization or backups.

## Bash prompt and time

The source's PS1 uses ANSI colors, octal box-drawing bytes, username, hostname, working directory, VPN helper output and a date/time. The /opt helper scripts are environment-specific and not supplied. Do not copy the prompt blindly into .bashrc. A simpler session-only example:

```bash
PS1='[\D{%Y-%m-%d %H:%M:%S}] \u@\h:\w\$ '
```

PS1 is Bash's primary prompt variable, not a PowerShell .ps1 file. Single quotes preserve escapes. Backslash-D formats time dynamically; backslash-u username, backslash-h short host, backslash-w directory, backslash-dollar privilege-sensitive prompt marker. Backslash-square-bracket pairs mark nonprinting sequences; ANSI escapes set colors. Command substitution and quoting determine when helper commands execute; an unescaped date substitution in double quotes can run at assignment rather than every prompt. The source's %D and %r are local US-style date and 12-hour time. Prompt display time does not prove command execution time.

## Logging and output

```bash
date -u +'%Y-%m-%dT%H:%M:%SZ'
script -a session.log
# Run only benign commands in the recorded shell.
exit
```

date reports UTC time; script records terminal dialogue, -a appends; exit ends the recorded child shell. Input logging options can record passwords even if echo is disabled. Avoid input logging and secrets while recording. Recording is not a complete or tamper-proof audit trail.

```powershell
Start-Transcript -Path $log -NoClobber
Get-Date -Format o
Stop-Transcript
```

Set $log to a new approved path first. Start-Transcript records supported host command/output activity; -NoClobber prevents overwriting; Stop-Transcript ends recording. The original examples use month-day-year filenames; a date-first UTC format such as 20261211T154600Z-training.log sorts more reliably across years. Logs support accountability but cannot independently prove lack of involvement in an incident. Corroborate with independent evidence.

```bash
printf '%s\n' 'Training result' >> results.log
printf '%s\n' 'Second result' | tee -a results.log
```

>> appends stdout; pipe transfers stdout; tee duplicates output to screen and file; -a appends. > replaces. Stderr is separate by default.

```powershell
"Training result" > $log
"Second result" | Out-File -Append -LiteralPath $log
```

PowerShell > replaces success output, Out-File -Append adds formatted text. Use a dedicated new file. Cmdlet pipelines pass objects; formatting output is not lossless serialization. Windows PowerShell and PowerShell 7 differ in encoding, and PowerShell 7.4 changed native stdout redirection behavior. Use CSV or JSON for structured results when appropriate.

tmux is a terminal multiplexer, not an emulator; recording requires explicit setup. Ghostty is an emulator mentioned in the source; exact automatic logging features not verified.

## Screenshots

A proof of concept demonstrates an observed result under stated conditions. Screenshots support context, not authenticity alone. Record time, source, and context, protect original, review redacted derivatives. [Flameshot](https://github.com/flameshot-org/flameshot) is a source-listed screenshot tool. [Peek](https://github.com/phw/peek) is deprecated and archived; use an already available supported recorder instead. Source screenshots and GIFs are not republished.

## Status

No questions or required practical; +10 displayed, not verified earned. Optional exercises remain in GitHub only. No user commands, installations, password vault changes or browser settings changed. Next: Section 3/22, actual title pending.

## References
Checked December 11, 2026: [Mozilla Sync](https://support.mozilla.org/en-US/kb/sync), [Sync data selection](https://support.mozilla.org/en-US/kb/how-do-i-choose-what-information-sync-firefox), [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [Proton Pass](https://proton.me/pass), [Proton plans](https://proton.me/pass/pricing), [Start-Transcript 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.host/start-transcript?view=powershell-5.1), [PowerShell redirection](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection), [Out-File](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/out-file), [util-linux script](https://man7.org/linux/man-pages/man1/script.1.html), [tmux](https://github.com/tmux/tmux/wiki/Getting-Started), [Peek deprecation](https://github.com/phw/peek), [GitHub secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning).
Further reading: [Bash manual](https://www.gnu.org/software/bash/manual/), [GNU coreutils](https://www.gnu.org/software/coreutils/manual/). Direct retrieval of the Bash prompt and GNU tee HTML subsections failed; general syntax explanations are not independent tests of those pages.

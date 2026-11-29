# 23 — Knowledge Check

Independent study notes for HTB Academy Getting Started Section 23/23. Two mandatory questions, +20 each. Published flags corroborated by multiple independent sources; no live target testing or submission performed by the assistant. This is a separate assessment machine, not Nibbles.

![Assessment methodology](Assets/23-Knowledge-Check.svg)

[Offline evidence checklist](Assets/23-Knowledge-Check-Interactive.html) — download and open locally.

## 1. Assessment methodology

The supplied lesson asks students to apply the whole module independently. It emphasizes iterative enumeration, quick and comprehensive TCP scans, web footprinting, application identification, public vulnerability research, an initial foothold, terminal concepts, manual/automated system review and privilege escalation. It describes two possible foothold methods (manual and Metasploit) and two possible privilege-escalation methods, without naming the exact techniques. Those alternative methods are optional practice rather than additional submitted questions.

| Stage | Purpose | Tools from the lesson |
|---|---|---|
| Service discovery | Establish a service inventory | Nmap |
| Web footprinting | Identify applications and exposed resources | WhatWeb, Gobuster |
| Research | Correlate product/version and public advisories | SearchSploit, public documentation |
| Initial access | Assess authorized execution boundaries | Manual assessment, Metasploit |
| Terminal concepts | Understand terminal capabilities | Python 3 PTY |
| System review | Examine permissions and configurations | LinEnum, LinPEAS |
| Reporting | Organize evidence, evaluate impact and remediation | Offline notes |

Only test assigned targets. Network reachability does not imply permission to test unrelated systems. The source mentions optional /etc/hosts mapping; this is local name resolution, not a DNS change on the target. Preserve existing configuration and remove temporary mappings when finished.

## 2. Published assessment context

The matching external walkthroughs identify a GetSimple CMS installation, unlike the Nibbleblog example from earlier sections. One source reports Apache 2.4.41 and GetSimple 3.3.15; those are published historical observations, not a live scan of the current instance. The published account describes exposed application data, an execution boundary failure and overly broad sudo delegation. A privileged interpreter is especially risky because it can execute arbitrary program logic rather than a narrowly defined administrative operation. The lesson states there are two escalation methods; the supplied lesson does not specify the second, and no alternative was independently tested.

Do not treat a version string as proof of vulnerability, a prompt as proof of identity, or a published flag as proof of personal execution. Operational exploitation sequences, credentials, callback details and temporary target addresses are not reproduced.

## 3. Evidence and defensive lessons

| Observation category | Defensive response |
|---|---|
| Outdated CMS | Maintain supported dependencies and verify patch status |
| Public application data | Restrict access; move private data outside webroot |
| Unintended server execution | Enforce authorization, validate input, isolate service accounts |
| Excessive delegated privilege | Remove broad interpreter permissions; use narrowly scoped trusted operations |
| Assessment result | Record identity, scope, source, limitations and remediation |

Safe local read-only examples: id, whoami, pwd, ip route, sudo -l (may prompt for authentication). No actual commands executed for this assessment. For UniTrack and ProTrack-MX, apply least privilege, secure storage, dependency review and audit logging to owned development environments.

References: https://nmap.org/book/man.html ; https://github.com/urbanadventurer/WhatWeb ; https://github.com/OJ/gobuster ; https://www.exploit-db.com/searchsploit ; https://github.com/rebootuser/LinEnum ; https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS ; https://docs.metasploit.com/ ; https://www.sudo.ws/docs/man/sudoers.man/

[Assessment evidence guide](Guides/Knowledge-Check-Evidence-and-Review.md) · [Module review guide](Guides/Getting-Started-Module-Review.md)

## Questions and Answers

### Question 1 (+20 points)

Spawn the target, gain a foothold and submit the contents of the user.txt flag.

**Published answer:**

```text
7002d65b149b0a4d19132a66feed21d8
```

Explanation: this is the user-level flag for the final assessment, not the Nibbles user flag. Multiple published walkthroughs agree. No current-instance retrieval or acceptance verified.

### Question 2 (+20 points)

After obtaining a foothold on the target, escalate privileges to root and submit the contents of the root.txt flag.

**Published answer:**

```text
f1fba6e9f71efb2630e6e34da6387842
```

Explanation: this is the final assessment's root-level flag, not the earlier Nibbles root flag. Multiple published sources agree. No current-instance retrieval or acceptance verified.

Sources (checked November 29, 2026): [0x3bdo](https://3bdo-fathi.github.io/posts/htb-academy-part-1-getting-started/), [remoteshell.zip](https://remoteshell.zip/gettingstarted/), [Bukhari's Archive](https://b3ta-blocker.github.io/blog/knowledge_check/). HTB publication guidance permits free Academy courses: https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines

All 23 supplied sections are documented. Module completion and 40-point reward await learner confirmation. No purchase or installation needed to submit published candidates. Browser functionality not independently tested.

# 19 — Nibbles: Alternate User Method — Metasploit

Independent study notes based on the supplied HTB Academy Getting Started Section 19/23. No mandatory question or flag. Historical course output is not a new test.

![Framework and evidence atlas](Assets/19-Nibbles-Metasploit.svg)

[Offline module terminology explorer](Assets/19-Nibbles-Metasploit-Interactive.html) — download and open locally.

## 1. Framework versus manual methodology

Metasploit Framework organizes authorized vulnerability assessments into reusable modules, configurable options, execution behavior, sessions and reporting. The historical Nibbles case revisits the authenticated file-upload weakness described in Section 17, using a framework module instead of manually interacting with the upload feature. The underlying security flaw and permission boundary are the same. Automated tools are not substitutes for understanding prerequisites, scope, side effects or evidence.

| Component | Purpose |
|---|---|
| Exploit | Tests or leverages a vulnerability |
| Payload | Defines execution behavior |
| Auxiliary | Supporting security assessment functionality |
| Encoder | Transforms payload representations |
| Post | Operations associated with existing sessions |
| Meterpreter | Advanced Metasploit session environment |

## 2. Historical module metadata

| Field | Source information |
|---|---|
| Application | Nibbleblog |
| Version | 4.0.3 |
| Module description | Nibbleblog File Upload Vulnerability |
| Category | Multi-platform HTTP exploit |
| Disclosure date | 2015-09-01 |
| Rank | Excellent |
| Check support | Yes |

Rank describes expected module reliability, not vulnerability severity or a guarantee of success. Check support means the module provides a check capability; checks may still cause traffic or side effects. A version match is not proof of exploitability. The course discusses a module search and selection from the console. The supplied example assumes authenticated application access.

Read-only console terminology (if already available; no installation required):
- msfconsole: starts the interactive framework console.
- help: lists console commands.
- search: finds modules by metadata.
- info: describes a module and its references.
- show options: displays its configuration fields and required status.

No module was launched by the assistant. The source's target-specific credentials, runnable exploit configuration, callback setup and execution sequence are not reproduced.

## 3. Understanding configuration fields

| Field | Meaning |
|---|---|
| RHOSTS | Remote host(s) in the authorized assessment scope |
| RPORT | Remote TCP port |
| SSL | Whether the outgoing connection negotiates TLS |
| TARGETURI | Application base path |
| USERNAME / PASSWORD | Authentication fields for modules that require them |
| VHOST | HTTP virtual host |
| Proxies | Optional proxy-chain configuration |
| LHOST | Local/listen address used by a callback-capable payload |
| LPORT | Local/listen port used by a callback-capable payload |

The example distinguishes an exploit module's options from its payload's options. Required fields and defaults vary by module, framework version and environment. The example names tun0 as a VPN interface. A VPN interface is not universally named tun0; authorized connectivity depends on routing and access policies. Never publish live lab credentials, session identifiers or VPN details.

## 4. Command shell versus Meterpreter

The source contrasts a PHP Meterpreter reverse-TCP payload with a generic reverse-TCP command shell. A command shell exposes a command interpreter, while Meterpreter offers a richer framework-managed session interface. A reverse connection is initiated from the remote environment toward a listener. Neither shell type inherently grants root privileges. The course chooses a command shell to compare against the earlier manual example. Operational payload selection and deployment are not included here.

| Feature | Command shell | Meterpreter |
|---|---|---|
| Interaction | Operating-system command interpreter | Framework-managed session commands |
| Terminal semantics | May be limited | Depends on session and platform |
| Permissions | Existing execution identity | Existing execution identity |
| Evidence | Record actual output | Record actual output and session type |

See [Types of Shells](10-Types-of-Shells.md) and [Initial Foothold](17-Nibbles-Initial-Foothold.md).

## 5. Interpreting historical results

The course reports a reverse TCP handler, a command shell session, and deletion of image.php. Session creation indicates the historical module established a communication channel. The cleanup message reports one artifact removed, not independent proof that all changes were reverted. The lesson's historical identity output:

```text
uid=1001(nibbler) gid=1001(nibbler) groups=1001(nibbler)
```

The reported session is non-root. Section 18 explains the separate privileged-script configuration weakness. Do not conflate application access, initial OS access and privilege escalation. See [Section 18](18-Nibbles-Privilege-Escalation.md).

## 6. Manual versus framework-assisted assessment

| Property | Manual method | Framework-assisted method |
|---|---|---|
| Learning benefit | Understand individual requests and trust boundaries | Understand module abstraction and configuration |
| Efficiency | More individual investigation | Reusable automation |
| Verification | Independently interpret each result | Independently verify tool output |
| Cleanup | Plan and verify changes | Review automatic cleanup and verify separately |
| Reporting | Evidence, impact, limitations and remediation | Same requirements |

The course encourages studying several methods, keeping detailed notes and practicing in authorized environments. It also mentions other possible local weaknesses; those are hypotheses, not confirmed findings. No alternate exploitation research or testing is needed for this section.

For UniTrack and ProTrack-MX, the defensive takeaway is to prevent authenticated users from crossing unintended execution boundaries: update dependencies, validate and isolate uploads, restrict service-account privileges, monitor unexpected process activity and verify cleanup after authorized tests.

[Framework terminology](Guides/Metasploit-Module-Terminology.md) · [Manual versus framework-assisted assessment](Guides/Manual-and-Framework-Assisted-Assessment.md)

References: https://github.com/rapid7/metasploit-framework ; https://docs.metasploit.com/ ; https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html

## Questions and Answers

No mandatory questions or required flags appear in supplied Section 19. The source's Next Steps suggestions are optional practice, not submission requirements. No installation, payment, lab launch or live execution performed. Study documentation complete; platform completion and browser functionality not independently verified. Next: Mark Complete & Next and Section 20.

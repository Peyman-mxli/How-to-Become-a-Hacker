# Practitioner toolbox and project applications

[Classroom](README.md)

Tools are means, not objectives. Start with an authorized, isolated environment; determine the evidence question before using any tool. Examples below do not assert a vulnerability in any real project.

| Tool category | Free option | Use |
|---|---|---|
| Notes/reporting | Markdown, Git | Version sanitized findings and coverage |
| Local hashing | sha256sum, PowerShell Get-FileHash | Integrity reference for synthetic evidence |
| Web review | Browser developer tools, OWASP WSTG | Inspect expectations and approved dummy account workflows |
| Packet evidence | Wireshark, tcpdump | Observe approved local or supplied traffic; capture scope matters |
| Source analysis | VS Code, git diff | Inspect changes and explain design |
| Risk modeling | Offline spreadsheet or the included HTML | Compare hypothetical priorities and decisions |

See [Command reference](Command-Reference.md) for local-only evidence handling. No tool installation or target activity is necessary for this section.

### Fictional UniTrack scenario

Use an isolated local staging clone and seeded records. Design a role matrix across administrative staff, teachers and students, with expected permissions for read and update operations. Retain only dummy identifiers. A security requirement is testable when it specifies roles, action, resource, expected decision and relevant context. Actual production tests require separate authorization and planning. A test case can be drafted without connecting to the project.

### Fictional ProTrack-MX scenario

For a fictional grade matrix, define role separation and group membership. Compare policy for teachers assigned to group A and an unrelated group B. A UI button being hidden is not proof of backend enforcement. Check the policy even on a new feature, plan logging constraints and track regression tests. Do not use student records from real classes.

### Free local exercise

Open the offline interactive classroom, choose a scope card and compare candidate versus validation evidence. Then write a fictional finding with a retest condition. Review the original practice exam. All optional activities can be done without HTB Pwnbox or any paid service.

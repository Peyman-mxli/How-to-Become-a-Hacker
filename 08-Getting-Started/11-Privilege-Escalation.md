# 11 — Privilege Escalation

Source: learner-supplied HTB Academy Getting Started Section 11/23. Independent educational notes. Two mandatory questions, +20 each. Candidate answers found in a matching published walkthrough; neither live retrieval nor platform acceptance independently verified.

![Privilege boundaries and defensive controls](Assets/11-Privilege-Escalation.svg)

[Offline privilege-risk explorer](Assets/11-Privilege-Escalation-Interactive.html) — download and open locally.

## 1. Understanding privilege boundaries

Privilege escalation is the acquisition of permissions beyond those originally assigned. Vertical escalation crosses a privilege level (ordinary user to root or Windows administrator/SYSTEM). Horizontal movement crosses an account boundary at a comparable privilege level. Root is UID 0 on Linux; Windows Administrator and LocalSystem are distinct security identities. Initial access as a service account such as www-data should not imply unrestricted administration.

Safe local inspection in one's own Ubuntu WSL2 terminal:

```bash
whoami
id
uname -r
dpkg -l
```

whoami shows effective username, id shows identity and groups, uname -r shows kernel release, dpkg -l lists Debian-family package records. Version strings alone do not establish vulnerability; confirm distribution backports, package status and advisory applicability.

## 2. Checklists and automated enumeration

The source names HackTricks and PayloadsAllTheThings as research checklists; LinEnum and linuxprivchecker for Linux, Seatbelt and JAWS for Windows, and PEASS (LinPEAS and WinPEAS). These tools collect configuration and environment evidence; they do not prove every highlighted finding. Automation may create noisy logs, trigger monitoring or expose sensitive data. Review tool provenance, scope and output carefully; manual review may be preferable.

The source's illustrative LinPEAS legend uses red/yellow for high-priority candidate findings, red for review, light cyan for console users, blue for users without consoles/mounts, green for common items and magenta for the current user. Colors are tool-version-specific and are not validated probabilities. The source sample reports kernel 3.9.0-73-generic and uid/gid 33 (www-data); historical illustration only. No script downloaded or run.

## 3. Kernel and installed software

Dirty COW (CVE-2016-5195) concerns a Linux kernel race involving copy-on-write memory management and unauthorized modification. Affected systems may allow local privilege escalation. Kernel exploits can destabilize a system; verify vendor updates and use approved isolated testing only. Windows likewise has local privilege escalation vulnerabilities. Review package inventories, supported versions and vendor advisories; on Windows, Program Files is one installation location, not a complete inventory.

References: https://nvd.nist.gov/vuln/detail/CVE-2016-5195 ; https://ubuntu.com/security/CVE-2016-5195 ; https://msrc.microsoft.com/update-guide/

## 4. Delegated permissions

Sudo delegates commands according to policy. SUID changes a program's effective user identity when supported; SGID is the analogous group mechanism. Windows access tokens contain identity, group and privilege information.

Read-only inspection of one's own account: `sudo -l` lists permitted commands and may request authentication. A rule like (ALL : ALL) ALL grants broad delegated authority; NOPASSWD suppresses authentication for the matching rule, not every command. The source illustrates an echo command delegated to a named non-root user. The -u option selects an authorized run-as identity. Broad shell-capable programs, wildcard rules and writable dependencies deserve careful review. GTFOBins and LOLBAS catalog behaviors of legitimate binaries and are useful for defensive policy review; presence of a binary does not establish an escalation path.

## 5. Scheduled tasks

Cron and Windows Task Scheduler automate jobs. A privileged job that runs untrusted writable scripts, searches unsafe paths or reads untrusted configuration crosses a trust boundary. Source examples: /etc/crontab, /etc/cron.d and /var/spool/cron/crontabs/root; locations vary. Secure ownership, restrictive permissions, absolute paths, fixed inputs and periodic review reduce risk. Do not install or modify privileged jobs for this lesson.

## 6. Exposed credentials

Configuration files, logs and command histories (Bash history, Windows PSReadLine) can accidentally store secrets. Password reuse can expand impact across accounts and services. Redact secret values from evidence; rotate exposed credentials, use separate credentials per service, restrict access, and avoid recording secrets in logs or Git. The source uses a historical PHP database connection example; no real credentials reproduced.

## 7. SSH keys

Public keys can be shared; private keys must remain confidential. The source names id_rsa and authorized_keys as common OpenSSH files. Private-key permissions such as 0600 limit access to the owner; the SSH client may reject an overly accessible private key. Server StrictModes separately checks ownership and permissions of relevant server-side files. The -i option selects an identity file; -p specifies the SSH port; ssh-keygen -f specifies output filename for an authorized new keypair. A key fingerprint identifies a key; it is not the private key. Unauthorized changes to authorized_keys can create persistent access; review, revoke and rotate keys after suspected exposure. Never publish private keys, live credentials or access artifacts.

## 8. Project applications

UniTrack: least-privilege service account, separate application/database identities, protected environment configuration, tightly scoped admin roles, safe scheduled backups and audit logs. ProTrack-MX: server-side role validation, Supabase RLS, separate service-role secret, no privileged key in client code, review administrative functions. No project changes performed.

| Risk | Defensive review |
|---|---|
| Kernel/software weakness | Vendor patch status and supported version |
| Overbroad delegated permissions | Least privilege and explicit command policy |
| Scheduled task | Ownership, writable dependencies and execution identity |
| Credentials | Secret storage, rotation and log redaction |
| SSH keys | Ownership, key inventory and revocation |

[Privilege identity and permissions](Guides/Privilege-Boundaries-and-Sudo.md) · [Kernel and scheduled task security](Guides/Kernel-and-Scheduled-Task-Security.md) · [Credential and SSH key security](Guides/Credential-and-SSH-Key-Security.md)

References: https://github.com/peass-ng/PEASS-ng ; https://github.com/rebootuser/LinEnum ; https://github.com/sleventyeleven/linuxprivchecker ; https://github.com/GhostPack/Seatbelt ; https://github.com/411Hall/JAWS ; https://www.sudo.ws/docs/man/sudo.man/ ; https://man.openbsd.org/ssh ; https://man.openbsd.org/sshd_config ; https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html

## Questions and Answers

### Question 1 — Horizontal privilege escalation (+20)

Using the provided SSH lab account, move to user2 and identify the contents of /home/user2/flag.txt.

**Published answer (candidate):**

```text
HTB{l473r4l_m0v3m3n7_70_4n07h3r_u53r}
```

**Explanation:** This challenge demonstrates an account boundary crossing and the importance of reviewing delegated sudo permissions. Restrict delegated commands and run-as identities to prevent unintended access.

### Question 2 — Vertical privilege escalation (+20)

Starting from user2, obtain the root user's flag in /root/flag.txt.

**Published answer (candidate):**

```text
HTB{pr1v1l363_35c4l4710n_2_r007}
```

**Explanation:** The published exercise illustrates the risk of inadequate protection of privileged SSH private keys. Protect private-key files with restrictive permissions and revoke exposed keys.

**Source:** [HTB Labs: Part 1 — Getting Started — Full Solutions](https://3bdo-fathi.github.io/posts/htb-academy-part-1-getting-started/), Privilege Escalation section. Both strings checked against the published answers on November 29, 2026. Actual lab retrieval, submission acceptance and +40 reward remain unverified. No live credentials or target endpoints included. [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines) permit free Academy course solutions.

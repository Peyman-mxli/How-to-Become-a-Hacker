# 18 — Nibbles: Privilege Escalation

Independent educational notes from the learner-supplied HTB Academy Getting Started Section 18/23. One required question (+20). Published flag corroborated by two sources. No live lab connection or execution performed.

![Privilege boundaries and evidence](Assets/18-Nibbles-Privilege-Escalation.svg)

[Offline privilege-policy explorer](Assets/18-Nibbles-Privilege-Escalation-Interactive.html) — download and open locally.

## 1. Starting position

Section 17 demonstrated a historical initial foothold under the non-root nibbler account (UID 1001). Section 18 examines a local privilege escalation caused by the combination of writable script content and overly broad delegated execution authority.

The historical home directory includes personal.zip. The source's unzip transcript identifies personal/stuff/monitor.sh. It is a server monitoring script attributed in its header to Tecmint. The learner-supplied excerpt shows a Bash interpreter declaration, environment-variable cleanup, and getopts handling for i and v options. It is not a complete script; no missing code is inferred.

## 2. Archive and file inspection

| Tool | Purpose |
|---|---|
| unzip | Extract ZIP archive contents |
| unzip -l | List archive members without extraction |
| cat | Print file contents |
| ls -l | Inspect ownership and permission bits |
| stat | Inspect file metadata |
| getopts | Parse short shell-script options |

Safe local example using an existing harmless archive owned by the learner:

```bash
unzip -l demo.zip
stat demo.zip
```

Review archive paths and contents before extraction; untrusted archives may contain unexpected entries. Do not run unknown scripts simply because a file has executable permissions.

## 3. Automated enumeration and transfer

The source uses LinEnum.sh to collect Linux configuration evidence. It revisits the Python HTTP server, wget and chmod from previous sections. Port 8080 is not a privileged port on typical Linux configurations, so root is not ordinarily needed to bind it. An HTTP 200 in server logs indicates a successful HTTP response; it does not establish file integrity or safety. Check trusted digests, script provenance and approved testing scope. Automation may produce sensitive logs or affect system performance.

| Concept | Meaning |
|---|---|
| python3 -m http.server | Simple development HTTP file server |
| wget | Downloads files from an authorized endpoint |
| chmod +x | Adds executable permission according to mode/umask |
| ./script.sh | Executes a file relative to the current directory, if permitted |
| LinEnum | Linux security configuration enumeration |
| HTTP 200 | Successful HTTP response |

See [Transferring Files](12-Transferring-Files.md). No enumeration script was downloaded, transferred or executed in this study session. Use a dedicated local folder and loopback for harmless HTTP demonstrations.

## 4. Root cause: writable privileged script

The source's historical sudo policy allows the nibbler account to run a particular monitoring script as root without a password. The same account can modify the script. The policy therefore trusts code controlled by a less-privileged identity. The risk is not NOPASSWD alone; it is the combination of execution authority and untrusted writable code or dependencies. The exact policy is represented here conceptually, not as a reusable escalation procedure.

| Control | Risk if missing |
|---|---|
| Root-controlled executable | Unprivileged user can alter privileged behavior |
| Protected parent directories | File may be replaced despite restrictive file mode |
| Protected dependencies | Sourced files or executables can undermine trust |
| Narrow sudo policy | Delegated authority may exceed intended operation |
| Change audit | Unauthorized modification may go unnoticed |

Safe local inspection of one's own account:

```bash
id
whoami
sudo -l
```

sudo -l lists permissions and may request authentication; it does not itself grant a root session. env_reset resets much of the environment; secure_path sets a controlled command search path; mail_badpass concerns notification behavior after incorrect authentication. Such defaults do not protect user-writable privileged scripts.

## 5. Historical evidence

The lesson reports that the insecure delegation resulted in execution under root:

```text
uid=0(root) gid=0(root) groups=0(root)
```

UID 0 identifies the Linux superuser. A prompt ending in # is not sufficient proof of identity; the id output is stronger evidence. This is source-reported historical output, not a new test. The lesson also emphasizes preserving original files and avoiding disruption. In a real assessment obtain explicit approval for changes, preserve evidence, use backups and coordinate cleanup; appending to a privileged file is still a security-sensitive modification and not inherently safe.

The source's operational payload, target-specific modifications and callback sequence are not reproduced. Defensive remediation: remove inappropriate sudo delegation, move approved scripts to administrator-controlled directories, restrict ownership and write permissions across the dependency chain, minimize privilege, monitor changes and review sudo logs.

## 6. Applying the lesson to owned projects

UniTrack and ProTrack-MX: avoid privileged jobs that execute content writable by application accounts; isolate backup and maintenance tasks, verify deployment artifacts and enforce role-based access. Use fixed server-controlled operations instead of arbitrary commands. Example review: a backup job should run with only the privileges necessary to read approved source data and write to approved backup storage. No project modifications made.

[Privileged script security guide](Guides/Privileged-Script-Ownership-and-Sudo.md) · [Linux enumeration evidence guide](Guides/Linux-Enumeration-and-Archive-Evidence.md)

References: https://www.sudo.ws/docs/man/sudoers.man/ ; https://www.gnu.org/software/coreutils/manual/html_node/Mode-Structure.html ; https://github.com/rebootuser/LinEnum ; https://docs.python.org/3/library/http.server.html

## Questions and Answers

### Question 1 (+20 points)

Escalate privileges and submit the root.txt flag.

**Published answer (candidate):**

```text
de5e5d6619862a8aa5b9b212314e0cdd
```

**Explanation:** The source demonstrates a writable monitoring script trusted by a root-level sudo rule. Historical execution identity is UID 0. The flag itself is not printed in the supplied lesson; the exact candidate is corroborated by the [HTB community forum](https://forum.hackthebox.com/t/getting-started-nibbles-privilege-escalation/321071) and [Getting Started full solutions](https://3bdo-fathi.github.io/posts/htb-academy-part-1-getting-started/) on November 29, 2026. Both sources agree. No current-instance retrieval or submission acceptance verified. No installation or purchase required to submit the candidate. Browser behavior of the companion not independently tested. Next Section 19.

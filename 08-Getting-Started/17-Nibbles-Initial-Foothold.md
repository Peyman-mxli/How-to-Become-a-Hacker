# 17 — Nibbles: Initial Foothold

Independent educational notes based on the supplied HTB Getting Started Section 17/23. One mandatory question (+20). Published answer identified in an external walkthrough; no live lab connection, authentication, upload or command execution performed by assistant.

![Initial foothold security atlas](Assets/17-Nibbles-Initial-Foothold.svg)

[Offline security evidence explorer](Assets/17-Nibbles-Initial-Foothold-Interactive.html) — download and open locally.

## 1. Initial foothold

An initial foothold is the first demonstrated access to a target system in an authorized security assessment. Administrative access within a web application is not necessarily operating-system administrative access. The historical lesson examines how an insecure upload feature can cross that boundary, and how process privileges determine the impact. The preceding lesson identified Nibbleblog 4.0.3; the Settings page corroborates that version.

| Administrative area | Intended purpose |
|---|---|
| Publish | Create posts, video posts, quotes and pages |
| Comments | Manage published comments |
| Manage | Manage posts, pages and categories |
| Settings | Configure the application and view version |
| Themes | Install selected themes |
| Plugins | Configure, install or uninstall plugins |

The source names Categories, Hello world, Latest posts and My image plugins. The My image feature is meant to accept image content. The key security lesson is that even an authenticated administrator must not be able to upload executable content unless explicitly required and safely isolated.

## 2. Upload security and validation

A file upload passes several trust boundaries: client request, authorization, type and size validation, image decoding, storage and later serving. A server must reject invalid images before persisting them, generate safe filenames, and ensure uploaded content cannot be interpreted as code.

The historical PHP warnings include imagesx(), imagesy(), imagecreatetruecolor(), imagecopyresampled(), imagejpeg() and imagedestroy(). They indicate invalid image resources, dimensions or decoding failure. A warning does not prove a file was rejected or accepted; cleanup and atomic storage behavior must be verified. Detailed server paths and line numbers in public warnings also reveal implementation details. The source reports that an executable file remained after image-processing failure. That is a historical observation, not a new test result.

| Control | Defensive purpose |
|---|---|
| Authorization | Limit who can upload and manage files |
| Extension allowlist | Reject unexpected file types |
| Content validation | Inspect actual bytes and decode expected formats |
| Size and dimension limits | Reduce resource exhaustion |
| Non-executable storage | Prevent server-side code interpretation |
| Atomic processing and cleanup | Avoid retaining failed uploads |
| Generic errors and protected logs | Avoid disclosing internal paths |

An independent defensive example for an owned Python application: accept only a successfully decoded image, re-encode to an approved format, save under a generated filename in private storage, and serve it through an authorized download route. Do not rely on the client's declared MIME type or file extension alone. No application changes made.

## 3. Remote code execution and process identity

Remote code execution (RCE) means an external request can cause code to run on the server. The course's historical output reports UID and GID 1001 for nibbler. This is evidence of execution under a particular account, not root privileges. It is more precise to say the reported command ran as nibbler; that does not independently establish the identity of every Apache process.

Safe local WSL examples:

```bash
id
whoami
pwd
command -v python3
```

id shows effective identity and groups, whoami shows the effective username, pwd reports the current directory, and command -v checks how a command resolves. The source also uses which to locate Python 3. The supplied example found /usr/bin/python3 after python was unavailable. A missing python command does not establish the absence of Python 3.

## 4. Reverse shell and terminal concepts

The source describes a remote process initiating an outbound TCP connection to a listener (reverse shell) and the use of a FIFO, network sockets, shell input/output and the tester's VPN interface. These concepts were introduced in Section 10. The example reports a shell with job control unavailable, then a Python 3 pseudoterminal. A PTY provides terminal semantics but does not grant privileges or authenticated transport. See [Types of Shells](10-Types-of-Shells.md).

| Concept | Meaning |
|---|---|
| FIFO | Named pipe for process communication |
| TCP listener | Process waiting for incoming network connections |
| tun0 | Example VPN tunnel interface |
| TTY | Terminal interface |
| PTY | Pseudoterminal providing terminal-like behavior |
| Job control | Shell management of foreground/background jobs |

The lesson cites PayloadsAllTheThings and HighOn.Coffee as shell references and mentions an alternative Metasploit approach. Operational upload payloads, callback deployment and shell-upgrade sequences are not reproduced here. Defensive focus: restrict unexpected egress, isolate web service accounts, monitor suspicious child processes, and investigate unexpected executable files in upload storage.

Safe local terminal inspection: tty, stty -a, stty size, echo "$TERM". No shell session created by the assistant.

## 5. Historical evidence and next checkpoint

The course reports two files in the training account's home directory: user.txt and personal.zip. The former is the required training flag file; the latter is introduced as a later investigation artifact. The lesson does not itself print the flag. The published candidate below matches the exercise, but it has not been retrieved from the learner's live instance.

| Observation | Interpretation |
|---|---|
| Settings reports v4.0.3 | Version corroboration |
| Image-decoding warnings | Validation or processing failure |
| Executable upload remained | Historical storage boundary failure |
| UID 1001 | Execution under a non-root account |
| Python 3 available | Runtime observation |
| user.txt and personal.zip listed | Historical evidence of lab progress |

## 6. Project applications

For UniTrack and ProTrack-MX: enforce role checks server-side, validate and re-encode uploaded images, store files outside executable directories, constrain service accounts, keep secrets outside public storage, restrict unnecessary outbound traffic and log security-relevant events. For example, a malformed avatar upload must be rejected without leaving a file that can be executed or retrieved publicly. Use owned staging environments and harmless fixtures.

[Secure upload guide](Guides/Secure-Image-Upload-and-Storage.md) · [Execution identity and terminal concepts](Guides/Execution-Identity-and-Terminal-Concepts.md)

References: https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html ; https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html ; https://docs.python.org/3/library/pty.html ; https://www.gnu.org/software/coreutils/manual/html_node/id-invocation.html

## Questions and Answers

### Question 1 (+20 points)

Gain a foothold on the target and submit the user.txt flag.

**Published answer (candidate):**

```text
79c03865431abf47b90ef24b9695e148
```

**Explanation:** The supplied lesson demonstrates an authenticated image-upload validation failure that allowed historical execution as the nibbler account, and identifies user.txt in that training account's home directory. The actual flag is not printed in the lesson; it was located in the matching [published walkthrough](https://3bdo-fathi.github.io/posts/htb-academy-part-1-getting-started/) on November 29, 2026. Current-instance retrieval and HTB acceptance remain unverified. No live target address or credentials included. No installation or purchase necessary to submit the candidate. Browser functionality of companion not independently tested. Next Section 18.

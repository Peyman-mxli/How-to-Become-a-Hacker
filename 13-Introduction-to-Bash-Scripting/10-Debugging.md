# 10 — Debugging

[Module index](README.md) | [Expanded classroom](Section-10-Debugging/README.md) | [Command reference](Tools/10-Debugging-Commands.md) | [Offline simulator](Assets/10-Debugging.html)

## Objectives and prerequisites
Use Bash already installed on Linux or WSL. Learn to reproduce a defect, distinguish syntax/runtime/logic/permission errors, compare xtrace and verbose mode, identify actual executed branches, isolate traces from normal output, and verify fixes. Source lesson covers -x and -v; syntax checks, scoped tracing, ShellCheck and regression testing are supplemental original material. No Pwnbox, external network or installation is required.

![Eight debugging concepts](Assets/10-Debugging.svg)

## 1. Debugging workflow
Record expected versus actual behavior, isolate a minimal reproducible case, check syntax, trace the relevant execution path, find root cause, apply the smallest appropriate correction, and rerun success and failure cases. Debugging may reveal security defects such as unvalidated input or unsafe expansion. Use synthetic inputs and authorized local test environments; this lesson does not perform exploitation, CPU/assembler analysis or code injection.

## 2. Xtrace (-x)
The supplied CIDR.sh invocation without arguments executes its argument guard, prints usage and exits 1. Bash shows expanded simple commands before execution, typically prefixed by + (PS4). Trace is not a guarantee that a traced command succeeds. The source's [ test checks $# against 0, echo prints text, -e interprets escape sequences, $0 expands to the script invocation name, and exit 1 terminates with a nonzero status. The alternate branch is skipped. Do not run full network scripts merely to obtain traces: -x executes commands. Use the local original fixture:
```bash
bash -x debug.sh
```
Observed stderr (Bash 5.2.37):
```text
+ ((  0 != 1  ))
+ printf 'Usage: %s LABEL\n' debug.sh
Usage: debug.sh LABEL
+ exit 1
```
Status 1, empty stdout. This fixture checks for exactly one argument with arithmetic comparison; it is not a verbatim copy of the HTB script. For a valid input:
```bash
bash -x debug.sh 'local report'
```
The trace shows the count test, assignment and expanded printf arguments; stdout is Report: local report and status 0. Quoted input is a single argument.

## 3. Verbose (-v)
bash -v file.sh prints shell input lines as they are read. It may include comments and unexecuted branches within a parsed compound command. It does not necessarily print the complete file after an early exit. bash -x -v file.sh or bash -xv file.sh combines source lines and executed-command traces. Verbose mode does not mean line-by-line stepping or CPU debugging. By default trace and verbose lines go to stderr; normal stdout can be kept separate. The historical TLDP source contains a misleading reference to stdout for xtrace; local tests and GNU documentation establish stderr behavior.

## 4. Syntax and runtime
bash -n file.sh reads and parses without executing the script body. A successful parse is not proof of correctness, safe behavior or available dependencies. A deliberately incomplete if statement returned status 2 in the local test. Use bash -n on each file separately: subsequent filenames in a single bash invocation are positional arguments, not additional files to parse. A runtime trace can execute changes; review scripts first, use a disposable directory and avoid elevated privileges.

## 5. Targeted debugging and evidence
set -x enables tracing from that point, set +x disables it. set -v / set +v similarly control verbose input. PS4 can add source filename and line number. The original selective.sh fixture demonstrates count=2 then count=5 and prints Total: 5. Single-quote PS4 at assignment to defer expansion until trace emission.
```bash
bash -x debug.sh 'local report' >stdout.txt 2>trace.txt
rc=$?
printf 'status=%s\n' "$rc"
```
> truncates files; use a fresh scratch directory. 2> redirects stderr; trace.txt includes both diagnostics and traces. For separation use BASH_XTRACEFD with an already-open dedicated descriptor; see guide. Never capture real passwords, tokens, private keys, production environment variables or sensitive command arguments. set +x alone cannot prevent leaks if verbose mode or other logging remains enabled. Redact before sharing; do not commit trace files.

## 6. Supplemental static analysis and testing
ShellCheck is a free static-analysis tool, not a debugger that executes programs. Optional Ubuntu/WSL install: inspect apt-cache policy shellcheck, then sudo apt update and sudo apt install shellcheck from trusted repositories if desired. Verify shellcheck --version and run shellcheck debug.sh selective.sh. Read diagnostics in context; fix root causes rather than blindly suppress warnings. It is not installed in the isolated environment used here, so lint results are not claimed. Bash options -u, -e and pipefail change behavior, not merely logging; apply intentionally and test. A false | true pipeline produced 0 without pipefail and 1 with pipefail in our test. errexit has conditional exceptions; use explicit checks for expected failures.

## 7. Module integration
Arguments, comparisons, arrays, arithmetic, read/case, tee, loops and functions all benefit from tracing. Debugging the earlier source menu's quoted wildcard is a logic test; testing wrong argument counts is a boundary test; checking failures before dependent functions is a status test. Use original local fixtures rather than broad network enumeration. For an application like UniTrack, use redacted synthetic configuration checks and regression tests; no project changes are needed.

## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

## Questions and Answers
No mandatory question or graded practical in the supplied final section. +15 displayed, not verified earned. Both local scripts syntax-checked and executed with Bash 5.2.37; invalid syntax and pipeline status independently tested. ShellCheck not installed or run, HTML not browser-tested. Module documentation complete; HTB completion remains pending evidence.

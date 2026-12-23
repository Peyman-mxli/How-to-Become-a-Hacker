# 06 — Input and Output

[Module index](README.md) | [Expanded classroom](Section-06-Input-and-Output/README.md) | [Command reference](Tools/06-IO-Commands.md) | [Offline simulator](Assets/06-IO.html)

## Objectives and prerequisites
Use existing Bash and GNU coreutils in Linux/WSL2. No package installation, network target, privilege escalation or external request is required. Learn how to pause for input, dispatch a single approved menu action, redirect file descriptors, copy output with tee, and distinguish live output from command substitution. Source CIDR snippets are reviewed statically; practice uses synthetic local fixtures.

![Input and output visual atlas](Assets/06-IO.svg)

## 1. Input control
```bash
if ! IFS= read -r -p "Enter a label: " label; then
    printf 'Input unavailable\n' >&2
    exit 2
fi
printf 'Selected: <%s>\n' "$label"
```
read is a Bash builtin that consumes a line by default. -p displays a prompt without a trailing newline when input is from a terminal; it is not displayed for redirected or piped input. -r preserves backslashes; IFS= prevents trimming/splitting of whitespace in this one read. label is the destination variable, not an expansion. No input, EOF, timeout or read error can give a nonzero status; check it before dispatching. An empty line can still succeed and should be validated separately. Other options: -s disables terminal input echo, -t seconds sets a timeout, -n N reads up to N characters respecting delimiter, -a stores words in an indexed array, -u FD reads another descriptor. Hidden input is not guaranteed safe storage; do not log secrets. Use fixed printf format strings instead of relying on echo -e for untrusted text.

## 2. Source menu and dispatch
The source displays numbered options with echo -e, which interprets escape sequences: backslash-t tab, backslash-n newline. read -p waits for a selection and stores opt. case matches patterns in order, ) opens the selected clause, ;; terminates it, esac closes the construct. Source options 1 network range, 2 ping, 3 network range then ping if first succeeds via &&, quoted "*" matches only a literal asterisk. To match all other inputs use unquoted * as final fallback. Explicit exit option and invalid input distinction are preferable to silently exiting. The menu itself is not an authorization mechanism: ensure scope is checked independently before real actions. Option 2 in source may need earlier range discovery to populate its data, and multiple IP ranges may overwrite variables (see Section 1 analysis). 
```bash
summary() { printf 'Local fixture summary\n'; }
details() { printf 'Local fixture details\n'; }
case "$opt" in
    1) summary ;;
    2) details ;;
    3) summary && details ;;
    q) exit 0 ;;
    *) printf 'Invalid selection\n' >&2; exit 2 ;;
esac
```
No remote operations are performed in this original example.

## 3. Standard streams and redirections
FD 0 stdin, FD 1 stdout, FD 2 stderr. > file opens/truncates stdout destination; >> appends; < reads a file; 2> directs stderr; 2>&1 duplicates current stdout descriptor to stderr; pipe connects stdout of left command to stdin of right. Redirections are evaluated left-to-right, so > file 2>&1 differs from 2>&1 > file. Existing file content may be lost with > or plain tee. Protect logs using controlled directories, permissions and unique names. /dev/null discards data; do not hide important errors during troubleshooting.

## 4. tee and cat
```bash
printf '%s\n' 'first record' | tee results.txt
printf '%s\n' 'second record' | tee -a results.txt
cat results.txt
```
tee copies stdin to stdout and each named file. Plain tee truncates an existing file; -a or --append appends (creates file if absent). -- ends options on GNU tools, useful for paths beginning with hyphens. tee alone copies stdout of upstream, not its stderr; use 2>&1 before the pipeline only when mixed logging is appropriate. tee is not a guarantee of immediate display if upstream buffers, or of success if upstream fails. Multiple file arguments produce copies, not separate streams. cat concatenates files in order, does not label their boundaries or add a newline if missing.

## 5. Command substitution and pipeline status
`data=$(printf 'fixture\n' | tee output.txt)` writes file and captures tee stdout in data; it does not display that stdout live. Command substitution strips trailing newline characters, preserving embedded newlines. `printf '%s\n' "$data"` displays after completion. To show output as produced and save, use direct pipeline; to capture as well, read the saved file afterward, or deliberately route an additional output to a terminal only when appropriate. Avoid indiscriminate /dev/tty writes in noninteractive scripts. By default pipeline status is last command status; set -o pipefail uses rightmost failing stage or 0. PIPESTATUS array preserves individual stage statuses only until next command. Capture immediately. A file can be partial even when tee reports failure; validate all relevant stages.
```bash
( set -o pipefail; false | tee /dev/null; printf 'pipeline status=%s\n' "$?" )
```
Expected pipeline status=1. Use conditional pipeline checks and distinguish no-match from errors (grep commonly 1=no match, 2=error).

## 6. Static analysis of supplied pipelines
The source performs DNS lookup with host domain, filters English-formatted IPv4 results using grep "has address", extracts the fourth space-separated field via cut -d" " -f4, saves to discovered_hosts.txt via tee, and captures into hosts. host is a DNS client, grep filters lines, cut selects a delimited field. This parsing depends on output format and whitespace; not robust to arbitrary records, CNAMEs, IPv6 or formatting changes. Quote validated arguments in actual scripts, account for source-specific syntax and use structured/resolver output where available. 
The source network_range calls whois per IP then filters NetRange or CIDR with GNU grep's basic-regex alternation escape (a more portable explicit ERE is grep -E 'NetRange|CIDR'); tee -a appends CIDR.txt. A separate WHOIS call plus awk '{print $2}' extracts whitespace-separated second field; repeated requests can differ or fail. prips enumerates IPv4 ranges; potentially large expansion can consume resources and may be outside permission. WHOIS schemas vary by registry; CIDR values can be multiple or absent; no WHOIS lookup or address expansion is required here. netrange capture is later printed, not live in tee; hosts capture likewise. cat discovered_hosts.txt CIDR.txt concatenates the two text files. Source output is historical illustration, not a current lookup or authorized target.

## 7. Defensive applications
Use explicit approved choices, safe defaults, and clear logging of actions and statuses, with audit data access controlled. Avoid storing sensitive server output in public GitHub. Menu decisions should fail closed on EOF/unknown selections. For UniTrack, a local-only deployment checklist can record fabricated validation results without production data or credentials. Read [original labs](Section-06-Input-and-Output/05-Lab.md) for reproducible output.

## References
- [GNU Bash builtins: read](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)
- [GNU redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
- [GNU command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html)
- [GNU tee](https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html)
- [GNU cat](https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html)

## Questions and Answers
No mandatory question or graded live practical appears in the supplied Section 6 material. +15 section XP displayed; platform completion and earned XP not verified. Optional classroom tasks use local fixtures only.

# 04 — Comparison Operators

[Module index](README.md) | [Expanded classroom](Section-04-Comparison-Operators/README.md) | [Command reference](Tools/04-Comparison-Commands.md) | [Offline simulator](Assets/04-Comparison.html)

## Prerequisites and objectives
Use an existing Bash installation on Linux or WSL2. Check `bash --version`; no Pwnbox, installation, privileges or network is required for this lesson. Build on the argument guard from Sections 2–3. Learn string equality and ordering, integer comparisons, file predicates, compound logic, and substring/length conditions. Distinguish a predicate's exit status from a printed Boolean value.

![Eight original comparison panels](Assets/04-Comparison.svg)

## 1. Strings and ASCII
| Operator | Meaning |
|---|---|
| = / == | Equal (literal in [ ]; pattern in [[ ]] unless quoted) |
| != | Not equal |
| < / > | Lexicographic ordering |
| -z | Length zero |
| -n | Length nonzero |

`[ "${1-}" != "training" ]` compares first argument with a literal. [ is the test command and ] its closing argument. Quotes preserve one operand even when text contains spaces or wildcards. The default expansion handles unset input with nounset. Use = in portable sh; Bash also supports ==. Double brackets are a Bash conditional construct with no word splitting or pathname expansion on operands. The unquoted right side of == is a glob pattern, so quote literal operands. `[[ "$label" == *"$needle"* ]]` deliberately leaves surrounding stars active while treating needle as literal. Empty needle matches every string; validate if unwanted. =~ uses extended regex; do not confuse regex with glob syntax. Match is case-sensitive by default unless nocasematch is enabled.

ASCII contains 128 seven-bit codes (0–127, hex 00–7F). 0–31 and 127 are control codes; NUL at 0 is not universally an end-of-string character, although it terminates C strings and cannot be stored in ordinary Bash variables. A=65/41, B=66/42, C=67/43, D=68/44, a=97/61. `man ascii` opens locally installed manual; q quits. Ordering in [[ ]] depends on locale, not always ASCII. Use `LC_ALL=C bash -c '[[ A < a ]]'` for predictable byte-order comparison of ASCII. Contrary to the simplified source, Bash test also supports escaped/quoted < and > (otherwise parsed as redirections), but prefer [[ ]] for Bash ordering; POSIX test does not require ordering operators.

## 2. Integer tests
| Operator | Meaning |
|---|---|
| -eq | equal |
| -ne | not equal |
| -lt | less |
| -le | less or equal |
| -gt | greater |
| -ge | greater or equal |

```bash
if [ "$#" -lt 1 ]; then
    printf 'Missing argument\n' >&2; exit 1
elif [ "$#" -gt 1 ]; then
    printf 'Too many arguments\n' >&2; exit 1
else
    label=$1
    printf 'Accepted: %s\n' "$label"
fi
```
$# is trusted integer argument count. Quoted operands, numeric operator, and brackets form the test. then executes on status 0; elif is evaluated only if first test fails. exit 1 is application-specific failure. Exactly one empty quoted input still counts; validate content separately. The source string guard checks invalid input before extra count, so invalid first argument plus extra words reports the first problem. For exactly one allowed label, combine count and literal equality.

Use `[[ $# -gt 1 ]]` rather than the source's `[[ $# > 1 ]]`: latter is lexical (e.g. C locale compares 10 with 2 as lower). `(( count > 1 ))` is arithmetic; a nonzero result returns status 0. Validate external integers before arithmetic: Bash can evaluate expressions and uses fixed-width signed integer math, leading zeros may be octal. For a limited nonnegative count validate canonical decimal digits and length. Avoid untrusted arithmetic expressions.

## 3. File predicates
| Flag | Meaning |
|---|---|
| -e | resolved path exists |
| -f | regular file |
| -d | directory |
| -L / -h | symbolic link (including dangling) |
| -N | modification time later than access time |
| -O | owned by effective UID |
| -G | group matches effective primary GID |
| -s | size greater than zero |
| -r | readable by current execution context |
| -w | writable by current execution context |
| -x | executable or searchable directory |

Most file tests follow symlinks; -L tests link itself. A dangling link can satisfy -L and fail -e. -N relies on timestamps, which may not reflect each access due to relatime/noatime or filesystem behavior. -G is not simply membership in a supplementary group. Read/write/execute predicates reflect access checks, not just displayed mode bits; root, ACLs, mount policy, Windows-mounted WSL files and races matter. Path checks do not guarantee subsequent operations or prove authorization. For reading configuration, distinguish regular file from directory; use `[[ -f "$path" && -r "$path" ]]`, then attempt actual read and check result. No changes to sensitive files.

## 4. Logical operators and status
! negates, && requires both, || requires either. Short-circuit avoids evaluating unnecessary right-hand conditions. Group inside [[ ]] with parentheses for clarity. Outside brackets combine commands with && and ||; in portable shell use `[ -f "$path" ] && [ -r "$path" ]` rather than obsolete test -a/-o combinations. A true test returns 0, false 1; malformed tests may return 2. A nonzero status is not always an exceptional error. `if command; then ...` evaluates command status directly. Avoid using `A && B || C` as a general if/else substitute because C can run when A succeeds but B fails.

Source file decision: readable existing path returns 0; missing path returns 2; present but unreadable returns 1; final fallback 5. These are chosen script statuses, not universal definitions. Repeated checks can see changed state. A readable directory may pass -e and -r; -f is required for regular files.

## 5. Length, patterns, encoding and slicing
`${#text}` counts characters using current locale; `${text: -20}` extracts last 20 characters (space separates negative offset from :- default syntax); if shorter than 20, guard first. `printf '%s\n' "$suffix"` preserves exact data. `tail -c 20` counts bytes, not characters, and an extra echo newline changes the result.

Original exercise repeatedly transforms a variable using GNU base64 and observes a literal contained substring plus a strict length threshold. Encoding is reversible, not encryption. Preserve the supplied transformation exactly: unquoted expansion performs splitting/globbing, echo supplies a newline, GNU base64 wraps at 76 characters by default, command substitution removes trailing newlines. Changing quoting or wrap settings changes generated values. Bash length includes embedded newlines. For normal scripts prefer quoted printf and explicit wrapping; source replication is a special case. The exact assessment inputs, threshold, output and full solution are kept private. See [original offline lab](Section-04-Comparison-Operators/05-Lab.md) for different data.

## 6. Administration and defensive applications
Validate input before opening files, distinguish absent versus unreadable resources, validate a bounded count before math, and report precise exit statuses. A UniTrack deployment preflight can check local config existence and nonempty readability without printing credentials or modifying production. Tests are not a substitute for access-control enforcement, safe path resolution or actual I/O error handling. Only use authorized assets.

## References
- [GNU Bash conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)
- [GNU conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)
- [GNU pattern matching](https://www.gnu.org/software/bash/manual/html_node/Pattern-Matching.html)
- [GNU parameter expansion](https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html)
- [GNU Base64](https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html)
- [ASCII RFC 20](https://www.rfc-editor.org/rfc/rfc20)

## Questions and Answers
One supplied question (+30 available XP) asks for a suffix from a repeated encoding exercise when both substring and length predicates succeed. The actual exercise was executed in isolated Bash with GNU base64, and the exact response is supplied privately in chat. Assessment acceptance and earned XP are not verified. No required live lab.
Original self-check: Given `text="daily backup ready"`, how do you test whether backup is present? Use `[[ "$text" == *"backup"* ]]`. A true match returns status 0. See the classroom for extra review.

**Section 4 assessment correction — December 22, 2026:** The first privately supplied 20-visible-character Bash suffix did not match the expected HTB convention. Independent HTB forum discussion (https://forum.hackthebox.com/t/introduction-to-bash-scripting-comparison-operators/252507) describes counting a terminal newline; a matching independent published write-up and actual execution of `echo "$var" | tail -c 20` corroborated the corrected 19-visible-character response, with 20 bytes including newline. Corrected response sent privately; platform acceptance remains unverified. No exact assessment answer published.

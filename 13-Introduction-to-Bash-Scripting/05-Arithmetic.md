# 05 — Arithmetic

[Module index](README.md) | [Expanded classroom](Section-05-Arithmetic/README.md) | [Command reference](Tools/05-Arithmetic-Commands.md) | [Offline simulator](Assets/05-Arithmetic.html)

## Objectives and prerequisites
Use an existing Bash interpreter (Linux, WSL2 or Academy Pwnbox). Check `bash --version`. No package install, network target or privileged operations are needed. Learn integer calculations, arithmetic expansion, counter mutation, variable length and status-driven aggregation. Build on Sections 2–4.

![Eight arithmetic concepts](Assets/05-Arithmetic.svg)

## 1. Arithmetic operators
| Operator | Meaning | Demonstration | Result |
|---|---|---|---|
| + | addition | 10+10 | 20 |
| - | subtraction | 10-10 | 0 |
| * | multiplication | 10*10 | 100 |
| / | integer division | 10/10 | 1 |
| % | remainder | 10%4 | 2 |
| x++ | post-increment | x initially 1 | x becomes 2 |
| x-- | post-decrement | x initially 1 | x becomes 0 |

These seven source operations are not an exhaustive list. Bash also supports prefix increment/decrement, exponentiation (**), comparisons, shifts, compound assignments and Boolean/bitwise operators. Evaluation uses fixed-width signed integer arithmetic with no overflow checking; division by zero is an error. Integer division truncates toward zero, not toward negative infinity; remainder follows the signed dividend in Bash. For fractional arithmetic select a suitable decimal tool, not Bash integer division.

## 2. Arithmetic expansion versus command
`$(( expression ))` evaluates and substitutes a decimal integer; `(( expression ))` is a Bash command evaluating a numeric expression, modifying variables when assignments occur. It returns status 0 when the expression value is nonzero, status 1 when zero. `$(command)` is command substitution, capturing stdout, not arithmetic. In arithmetic context ordinary variable names can be referenced without a dollar sign. 
```bash
a=12
b=5
printf 'sum=%s difference=%s product=%s\n' "$((a+b))" "$((a-b))" "$((a*b))"
printf 'quotient=%s remainder=%s\n' "$((a/b))" "$((a%b))"
```
Expected sum=17 difference=7 product=60; quotient=2 remainder=2. printf uses fixed format; each quoted expansion is an argument. Precedence: multiplication, division and remainder before addition/subtraction; parentheses override. For example 2+3*4=14 vs (2+3)*4=20. Do not put unvalidated external text in arithmetic; variables can be interpreted as expressions. Bounded canonical decimal input, or explicit base after validation, avoids octal surprises (08 is invalid as octal). GNU Bash arithmetic docs list full operator precedence.

## 3. Modulus and counter operations
For nonnegative n and positive d: n = d*(n/d) + n%d, remainder between zero and d-1. `10%4` returns 2; `n%2 == 0` tests parity. Negative examples: -7/2=-3 and -7%2=-1. 
```bash
up=0
((up++))
printf 'up=%s\n' "$up"
((up+=1))
printf 'up=%s\n' "$up"
```
Expected up=1 then up=2. Postfix returns old expression value; prefix returns new one. A zero-valued result makes (( )) return status 1 even if mutation succeeded; `set -e` may terminate on standalone `((up++))` from zero. Prefer `up=$((up+1))` for straightforward counter updates with no accidental false arithmetic status. Prefix and += can also produce zero in general; do not call them universally safe under errexit. Use a predicate in if when status is intentional.

## 4. Character length
`${#text}` returns character count of a scalar under current locale. HackTheBox has ten ASCII characters. ASCII text has identical character and byte counts, but UTF-8 characters may occupy multiple bytes. `printf '%s' "$text" | wc -m` counts characters; wc -c counts bytes. echo typically adds a newline; command substitution removes trailing newlines. The scalar value, output byte stream and visible text are not identical. This distinction matters for exact assessments (Section 4) and real automation. For arrays, ${#array[@]} counts assigned elements, not all characters.

## 5. Source CIDR counter analysis (static only)
The supplied loop iterates over the already discovered address list; stat=1 resets control per host, while [ stat -eq 1 ] tests the gate. ping -c 2 requests two echo probes; > /dev/null redirects stdout, 2>&1 then duplicates that destination for stderr. $? is immediate status, 0 conventionally means ping received a response under its configured behavior. Both branches decrement stat, so while runs once per host; successful branch increments hosts_up and both branches increment hosts_total. Counters need initialization before the loop; use a separately initialized total and success counter. If a direct conditional checks a command, status cannot be accidentally overwritten by a subsequent log line. No reply is not proof a host is down: filtering, routing, timeouts, permissions and command errors can cause non-success. Distinguish operational errors from no reply when the implementation provides meaningful exit codes. Never probe outside explicit authorization; this chapter only simulates fixed statuses, not live traffic.

```mermaid
flowchart TD
 A[Next recorded status] --> B{Status zero?}
 B -->|Yes| C[Increment successful]
 B -->|No| D[Increment non-success]
 C --> E[Increment total]
 D --> E
 E --> F{More statuses?}
 F -->|Yes| A
 F -->|No| G[Print summary]
```

## 6. Defensive and project use
Count local validation results, successful backups, failed health checks and log categories. Example: deployment preflight has 4 local checks and 3 successes; integer percent 100*3/4=75. Guard total before division, distinguish skipped checks, and do not infer causes from a count. For UniTrack, use fabricated local fixtures; no production environment change. Avoid logging secrets. For large counters use suitable arbitrary-precision tools and reviewed input limits.

## References
- [GNU Bash shell arithmetic](https://www.gnu.org/software/bash/manual/html_node/Shell-Arithmetic.html)
- [Arithmetic expansion](https://www.gnu.org/software/bash/manual/html_node/Arithmetic-Expansion.html)
- [Conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)
- [Shell parameter expansion](https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html)
- [Redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
- [GNU wc](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html)

## Questions and Answers
No mandatory assessment question or graded live practical appears in the supplied Section 5 material. Section completion +15 XP is displayed; earned XP and platform completion remain unverified. Optional review and labs are in the classroom.

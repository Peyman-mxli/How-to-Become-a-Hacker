# 08 — Flow Control: Branches

[Module index](README.md) | [Expanded classroom](Section-08-Flow-Control-Branches/README.md) | [Command reference](Tools/08-Branch-Commands.md) | [Offline simulator](Assets/08-Branches.html)

## Objectives and prerequisites
Use existing Bash on Linux or WSL2. No installation or live target needed. Compare if/elif/else with case dispatch, understand pattern matching, implement fail-closed choices, track status and distinguish branch terminators. Source CIDR menu is analyzed statically; all examples are offline.

![Eight branch concepts](Assets/08-Branches.svg)

## 1. If versus case
An if condition evaluates command status and can use integer comparisons, file predicates, regex, or compound logic. A case compares one expanded word against ordered shell patterns. The source calls it switch-case, a useful analogy but Bash supports wildcards and pattern lists, not just literal equality. A numeric comparison such as greater-than is not a native case pattern; use if / (( )) for relational checks, or derive a category first.
```bash
n=12
if (( n>10 )); then
    printf 'above threshold\n'
else
    printf 'not above threshold\n'
fi
```
Expected above threshold. The arithmetic expression is true when nonzero; if examines status. Inputs to arithmetic should be validated.

## 2. Core syntax
```bash
case "$choice" in
    1) printf 'Summary\n' ;;
    2) printf 'Details\n' ;;
    q|Q) printf 'Exit\n' ;;
    *) printf 'Invalid choice\n' >&2; exit 2 ;;
esac
```
case starts, word is expanded, in introduces ordered patterns, ) separates pattern from body, ;; ends clause and stops case after match, esac closes. | separates alternative patterns within a clause, not a pipeline. If no pattern matches, case status is zero. Otherwise status is that of the last executed command list. Default must be last to avoid shadowing narrower patterns. A successful status does not prove a meaningful action occurred. Ordinary case word expansion is not subject to word splitting or pathname expansion; quoting improves clarity. Quote literal portions of patterns to prevent interpretation.

## 3. Source CIDR menu
read -p prints a terminal prompt without newline and reads into opt; source uses echo -e for tab/newline escapes. 1 calls network_range, 2 ping_host, 3 network_range && ping_host, "*" calls exit 0 only on literal star. Contradiction: source describes any other input exits, but quoted star does not match arbitrary input; unquoted * is wildcard. If no match, case completes with 0, so subsequent commands (if any) still run; at end of script it may appear to exit anyway. 
Option 3 executes sequentially, second only when first succeeds. A function's status is last command unless explicit return; a logging command can mask earlier error. Option 2 requires prerequisite data before use. Menu choice is not authorization; validate target scope separately, and do not expand allocations beyond agreement. Original classroom uses mock summary/details only, no network.

## 4. Pattern matching
| Pattern | Meaning |
|---|---|
| * | any sequence, including empty |
| ? | one character |
| [0-9] | one digit in C locale |
| *.txt | suffix .txt |
| q\|Q | either literal value |
| "*") | literal asterisk pattern |
| [!a] | one character other than a |

Pattern matching follows shell pattern rules, not full regular expressions. * alone matches any word; it is not regex repetition of previous token. Case order matters: a broad pattern before a specific one shadows the latter. Locale can affect ranges. Case-sensitive by default unless nocasematch enabled. Extension matching does not validate actual file type; use a suitable file parser or inspection when needed.

## 5. Terminators and status
| Terminator | Next action |
|---|---|
| ;; | stop after match (portable common form) |
| ;& | execute next clause body without testing its pattern |
| ;;& | test next pattern and execute on match |

The latter two are Bash 4+ extensions, not portable POSIX syntax. For menus, prefer ;;. 
```bash
case demo in
    d*) printf 'prefix\n' ;;&
    *o) printf 'suffix\n' ;;
esac
```
Expected prefix then suffix. With ;& in first branch, second body would run without testing. Avoid accidental fallthrough for consequential actions.

## 6. Robust menu design and projects
Read with IFS= read -r, guard failure/EOF, handle explicit quit separately, reject empty/unknown input with nonzero status, and use fixed functions with explicit success/failure. No eval or dynamic executable strings. Use AND short-circuit to enforce prerequisites and propagate failures. For UniTrack, implement a local checklist of simulated summary/details; do not touch production logs, configuration or authentication. Validate scope independently and avoid unnecessary privileges. For every branch test normal, invalid, blank and EOF inputs; also test failed first stage so second never runs. 
```mermaid
flowchart TD
 A[Read option] --> B{Read success?}
 B -->|No| E[Exit status 2]
 B -->|Yes| C{Pattern}
 C -->|1| S[Local summary]
 C -->|2| D[Local details]
 C -->|3| S2[Summary]
 S2 --> F{Success?}
 F -->|Yes| D
 F -->|No| X[Propagate failure]
 C -->|q| Q[Exit status 0]
 C -->|Other| E
```

## References
- [GNU Bash conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)
- [GNU Bash pattern matching](https://www.gnu.org/software/bash/manual/html_node/Pattern-Matching.html)
- [GNU read builtin](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU shell lists and AND/OR](https://www.gnu.org/software/bash/manual/html_node/Lists.html)

## Questions and Answers
No mandatory question or graded live practical appears in the supplied Section 8. +15 section XP displayed; earned XP and platform completion not verified. Optional classroom practice only.

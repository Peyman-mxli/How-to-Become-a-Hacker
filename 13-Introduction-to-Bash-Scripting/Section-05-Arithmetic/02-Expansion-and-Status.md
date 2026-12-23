# Chapter 2 — Expansion versus command
`$((expression))` substitutes an integer in a word. `((expression))` evaluates as a command and reports status 0 for a nonzero expression result, 1 for zero. `$(command)` captures stdout and strips trailing newlines. Distinguish the three parentheses patterns.
```bash
n=0
((n++))
rc=$?
printf 'n=%s status=%s\n' "$n" "$rc"
((++n))
rc=$?
printf 'n=%s status=%s\n' "$n" "$rc"
n=$((n-2))
printf 'n=%s\n' "$n"
```
Expected n=1 status=1; n=2 status=0; n=0. Capture $? immediately after the arithmetic command; printf overwrites it. The postfix expression yields the old value even though mutation occurs. Prefix yields new value. `((n-=1))` may return 1 if new value is zero.
A standalone arithmetic command returning 1 may trigger errexit (set -e) in contexts where active. Assignment-only `n=$((n+1))` normally returns 0 if expansion succeeds, so use it for uncomplicated counters. In `if (( n>0 )); then ...; fi` nonzero expression is deliberately a Boolean true. Syntax error or division by zero is not a normal false result: validate before evaluation.
[GNU conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html) · [Arithmetic expansion](https://www.gnu.org/software/bash/manual/html_node/Arithmetic-Expansion.html)

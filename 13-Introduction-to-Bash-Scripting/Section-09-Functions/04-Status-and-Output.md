# Chapter 4 — Return status and data channels
A function can return a status, print text, or intentionally change a caller-visible variable. Keep these channels distinct. return n ends the current function; exit n ends the shell context. No explicit return means last command status. Zero is success; nonzero failure or another documented condition. Status is eight bits, so return 256 is observed as 0. 126/127 describe executable failures; 128+n signals, 130 SIGINT. 255 is valid, and invalid numeric syntax for exit is not universally 128. Use an explicit contract.
```bash
count_args() {
    if (( $# == 0 )); then printf 'Missing arguments\n' >&2; return 1; fi
    printf '%s\n' "$#"
}
if result=$(count_args one two); then
    printf 'count=%s\n' "$result"
else
    rc=$?
    printf 'failed=%s\n' "$rc" >&2
fi
```
Expected count=2. Empty call produces stderr and status 1. $() captures stdout, not stderr, and strips trailing newlines. A plain assignment preserves substitution status; local result=$(...) usually returns local's status instead. Declare local result first. Capturing $? after printf captures printf's status, not the original. Do not use if ! action; then rc=$? when the original failure code is needed: ! inverts it. Check if action; then ...; else rc=$?; ...; fi instead. A && B requires A to return success; trailing logging can hide errors. Avoid relying solely on set -e.
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

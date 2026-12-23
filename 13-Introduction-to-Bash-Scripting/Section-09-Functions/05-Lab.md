# Chapter 5 — Offline practice and review
Prerequisites: existing Bash 5.x or compatible Bash; no network, install, elevated privileges or modified files. Open a terminal in this classroom directory. Run bash -n functions.sh && bash -n status.sh to check syntax.
```bash
bash functions.sh 'two words' '' '*'
bash status.sh one two
bash status.sh
printf 'failure status=%s\n' "$?"
```
Observed first output: count=3, <two words>, <>, <*>, inner=local, after=global. Second: count=2. Third: Missing arguments and failed=1 on stderr, then failure status=1. Try bash functions.sh with no arguments: expected count=0, inner=local, after=global. Try bash status.sh '' to verify a single empty argument is counted. Count validation is not content validation. Test status separately from stdout; stderr and stdout ordering can vary by capture environment. No cleanup required.

## Original review with answers
1. Must definitions be at top? No, they must execute before calls.
2. Does a direct function call spawn a new shell? No.
3. Which expansion preserves argument boundaries? "$@".
4. Can a nested function see a caller's local? Yes, dynamic scope.
5. Can return deliver a string? No; print data to stdout or use an explicit output binding.
6. Why declare local and assign separately? To avoid masking substitution status.
7. What is return 256? Status 0 in Bash; avoid wrapping.
8. What does command substitution remove? Trailing newline characters.
9. Does selecting a menu authorize a network operation? No.
No mandatory HTB assessment in this section.
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

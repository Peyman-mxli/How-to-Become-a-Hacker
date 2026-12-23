# Chapter 1 — Reproduce, isolate, fix and verify
A bug is a discrepancy between expected and actual behavior. Syntax errors prevent parsing; runtime errors arise during execution; logical errors may return zero while producing wrong output. Permission and dependency problems depend on environment. Security issues may appear under unexpected input; test only safe fixtures and authorized resources. Record the exact invocation, Bash version, expected result, actual stdout/stderr and exit status. Reproduce with the smallest harmless example. Use bash -n first, then inspect trace for the actual branch. Change one cause at a time, repeat baseline and edge cases, and record observed evidence separately from hypothetical output. Debugging is not the same as exploit development or a guarantee of correctness.
```bash
bash --version
bash -n debug.sh
bash debug.sh
printf 'status=%s\n' "$?"
bash debug.sh 'local report'
```
Observed missing argument status 1, valid input status 0, stdout Report: local report. The former is intentional validation, not a defect. A useful bug report includes version, invocation, input, expected/actual results, status, and reproducible test after the fix. Never attach private traces.
## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

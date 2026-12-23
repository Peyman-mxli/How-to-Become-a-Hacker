# Chapter 3 — Verbose mode and parser checks
-v (verbose) prints shell input lines as Bash reads them; -x traces expanded commands selected for execution. Combine as bash -xv debug.sh 'local report' or bash -x -v debug.sh 'local report'. A parsed conditional may appear in full, including commands not executed. Early exit can prevent later lines being read. Neither option is a step debugger. -n checks parsing without running the body. It cannot discover wrong arguments, missing utilities, failed permissions or logical errors.
```bash
bash -n debug.sh
bash -n selective.sh
printf 'if true; then\n' > bad.sh
bash -n bad.sh
printf 'syntax status=%s\n' "$?"
```
Observed first two status 0; incomplete if produced unexpected end of file, status 2. Create bad.sh only in a fresh scratch directory. Use separate bash -n invocations per file; additional filenames in the same invocation are arguments. Common mistakes: CRLF line endings, missing fi/done/esac, unmatched quotes, wrong interpreter. In VS Code select LF for Linux scripts and inspect shebang. Do not treat parse success as functional approval.
## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

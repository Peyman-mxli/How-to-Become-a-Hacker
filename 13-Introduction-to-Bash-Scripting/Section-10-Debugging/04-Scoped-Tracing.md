# Chapter 4 — Scoped traces, PS4 and evidence separation
set -x enables trace; set +x disables it. set -v and set +v toggle verbose input independently. Selective tracing reduces noise but must be enabled only on safe data. PS4 defines prefix; use single quotes to defer line-number expansion. The selective.sh fixture prints count=2, count=5 and set +x on stderr with source/line prefix; stdout Total: 5. No secret-bearing commands occur.
```bash
bash selective.sh >result.txt 2>trace.txt
cat result.txt
cat trace.txt
```
Optional dedicated descriptor pattern, in an isolated Bash process and fresh directory:
```bash
(
    exec 9>only-trace.txt
    BASH_XTRACEFD=9
    PS4='+ ${LINENO}: '
    set -x
    printf '%s\n' 'fixture'
    set +x
    unset BASH_XTRACEFD
)
```
exec 9> opens a descriptor without replacing the shell; BASH_XTRACEFD redirects xtrace only, not verbose input or ordinary diagnostics. Unsetting it closes the descriptor it was using; avoid assigning descriptor 2 then unsetting, which may close stderr. This dedicated descriptor snippet is documented but not executed in the local test. Trace logs may expose expanded secrets, and verbose mode can expose literal values. Disable both before sensitive operations; prefer never tracing sensitive inputs at all. Keep logs private, restrict access, redact carefully, and avoid committing them.
## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

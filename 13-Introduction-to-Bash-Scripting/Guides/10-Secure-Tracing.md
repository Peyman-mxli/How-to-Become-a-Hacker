# Field guide — Secure Bash tracing
Treat debugging output as sensitive. Expanded arguments, shell assignments, file paths, command substitutions and verbose source lines can reveal credentials or private data. Use synthetic labels instead of passwords, production tokens, private keys or database connection strings. Review a script before running it: -x and -v still execute its body. Prefer targeted set -x / set +x, independent verbose control and minimum privileges. Separate stdout and stderr in a fresh scratch directory; > truncates. Use umask 077 before creating confidential local logs if needed; avoid sharing raw traces. A dedicated BASH_XTRACEFD can separate trace from diagnostics; never unset it after assigning stderr descriptor 2. Disable tracing before any sensitive operation; use logs that intentionally omit values. Do not assume removing one visible token makes a trace safe. Never commit private trace data. No real secrets or network targets used in the tests.
## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

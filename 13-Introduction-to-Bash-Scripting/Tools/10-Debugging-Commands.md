# Command reference — Bash debugging
| Command | Purpose / caveat |
|---|---|
| bash --version | Identify interpreter version |
| bash -n script.sh | Parse one file without executing body |
| bash -x script.sh | Execute with expanded-command traces |
| bash -v script.sh | Execute and show shell input as read |
| bash -xv script.sh | Both modes |
| set -x / set +x | Enable / disable xtrace |
| set -v / set +v | Enable / disable verbose |
| PS4 | Trace prefix variable |
| BASH_XTRACEFD | Optional trace descriptor |
| >out.txt | Redirect stdout; truncate |
| 2>trace.txt | Redirect stderr; truncate |
| 2>&1 | Duplicate current stdout destination |
| $? | Latest exit status |
| set -o pipefail | Pipeline failure propagation |
| set -u | Unset variable checks; changes behavior |
| set -e | Conditional early exit; exceptions apply |
| command -v shellcheck | Check command availability |
| apt-cache policy shellcheck | Inspect candidate package |
| sudo apt update | Refresh configured APT package lists |
| sudo apt install shellcheck | Optional trusted-package installation |
| shellcheck --version | Inspect installed version |
| shellcheck script.sh | Static analysis, not execution |
| cat trace.txt | Read a local trace; inspect privacy first |

Use an isolated folder, original fixtures, reviewed code and no secrets. No new software needed for source lesson.
## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

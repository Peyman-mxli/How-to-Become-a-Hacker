# Chapter 5 — ShellCheck and optional offline regression lab
ShellCheck is a GPLv3 static analyzer for shell scripts. It identifies common quoting, expansion and portability mistakes; it does not run the script and is not proof of correctness. Check existing installation with command -v shellcheck and shellcheck --version. Ubuntu/WSL: apt-cache policy shellcheck checks available package; sudo apt update refreshes indexes; sudo apt install shellcheck installs from configured repositories. Review changes before accepting. Optional macOS installation through existing Homebrew: brew install shellcheck. Native Windows: use official release instructions or WSL. No paid tooling needed. Do not install anything merely to finish HTB. 
```bash
shellcheck debug.sh selective.sh
```
A diagnostic usually includes source location, code such as SC2086 and explanation. Inspect the suggested fix and test behavior. For example, unquoted echo $value can split whitespace or expand globs; prefer printf '%s\n' "$value". Do not automatically suppress warnings. ShellCheck was unavailable in our test environment; commands above are installation/use guidance, not observed lint results.

## Optional lab
In a new scratch directory with copies of the two fixtures, run:
1. bash -n debug.sh; bash -n selective.sh — each status 0.
2. bash -x debug.sh >out.txt 2>trace.txt — status 1, no stdout, usage and trace in stderr.
3. bash -xv debug.sh 'local report' >out.txt 2>trace.txt — status 0, stdout Report: local report, trace plus source lines.
4. bash selective.sh — status 0, Total: 5, three prefixed trace lines.
5. Create a deliberately incomplete if as described in Chapter 3; verify syntax failure, then remove that scratch file only.
6. bash -c 'false | true; printf "normal=%s\n" "$?"; set -o pipefail; false | true; printf "pipefail=%s\n" "$?"' — observed normal=0 and pipefail=1.
7. Optional ShellCheck only if installed. Inspect diagnostics and rerun tests after any change.
Cleanup: close the scratch session and delete only the files you created after checking their paths. Do not remove existing reports. 

## Review answers
Why use -n first? It parses without executing the body. Does -x execute commands? Yes. Does -v show only executed branches? No. Where does xtrace go by default? stderr. Does status 0 guarantee logic is correct? No. What risk does tracing introduce? Exposure of expanded sensitive values. Why check pipeline status? A successful final stage can conceal an earlier failure. Does ShellCheck replace testing? No.
## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

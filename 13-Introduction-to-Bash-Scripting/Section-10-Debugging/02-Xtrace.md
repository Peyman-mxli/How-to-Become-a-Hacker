# Chapter 2 — Xtrace and expanded commands
bash -x debug.sh executes the file and traces relevant expanded commands before execution. bash is the interpreter; -x enables xtrace; debug.sh is the input file; remaining words are positional arguments. A leading + is the default PS4 trace prefix. Nested expansions can repeat the first prefix character. Trace output shows the command after expansion, not every source line or every internal operation. Compare `label=$1` in source with `+ label='local report'` in observed trace. Quoting in a trace is a representation, not necessarily identical to source spelling. The first count check fails for a single argument, so the usage branch is not executed. Exit status is only known after execution. 
```bash
bash -x debug.sh 'local report' >out.txt 2>trace.txt
printf 'status=%s\n' "$?"
cat out.txt
cat trace.txt
```
Use a new scratch folder because > truncates. Observed status 0, stdout Report: local report, trace shows comparison, assignment and printf. In missing-input run, status 1 and usage is stderr. Never trace unreviewed destructive or network commands just to inspect them. GNU Bash xtrace normally goes to stderr, despite the older TLDP prose saying stdout.
## References
- [GNU Bash — the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [GNU Bash — Bash variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Linux Documentation Project — Debugging Bash scripts](https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_02_03.html)
- [ShellCheck project and installation](https://github.com/koalaman/shellcheck)
- [Ubuntu Noble ShellCheck manual](https://manpages.ubuntu.com/manpages/noble/man1/shellcheck.1.html)

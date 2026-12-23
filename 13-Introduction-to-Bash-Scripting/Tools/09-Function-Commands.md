# Command reference — Functions
| Syntax | Purpose |
|---|---|
| function name { commands; } | Bash definition |
| name() { commands; } | POSIX-style definition |
| name arg1 arg2 | Call with arguments |
| $1, ${10} | First and tenth argument |
| $# | Argument count |
| "$@" | Separate arguments |
| "$*" | Joined arguments |
| $0 | Script/shell name |
| ${FUNCNAME[0]} | Bash current function name |
| local name=value | Local binding |
| declare -g name=value | Explicit global in Bash |
| export name | Export variable to child environment |
| return n | Stop function with status |
| exit n | Exit current shell |
| $? | Most recent status |
| result=$(name arg) | Capture stdout; strip trailing newlines |
| printf '%s\n' "$value" | Fixed data format |
| >&2 | Redirect stdout to stderr |
| first && second | Run second on success |
| type -a name | Inspect command resolution |
| declare -f name | Print function definition |
| bash -n file.sh | Syntax check without execution |
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

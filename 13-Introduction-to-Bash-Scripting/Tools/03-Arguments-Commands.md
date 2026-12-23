# Command reference — Arguments, variables and arrays

| Syntax | Purpose / interpretation |
|---|---|
| bash --version | Installed interpreter version |
| bash -n file.sh | Parse without execution |
| chmod +x file.sh | Add execute permission; no sudo for owned file |
| ./file.sh arg | Direct execution using shebang |
| bash file.sh arg | Explicit Bash; script needs read access |
| $0 / $1 / ${10} | Invocation / first / tenth argument |
| $# / "$@" / "$*" | Count / separate args / joined args |
| $$ / $? / $! | Shell PID / latest status / background job PID |
| [ "$#" -eq 0 ] | Numeric equality; brackets are test command |
| exit 1 | Exit with nonzero status |
| name="value" | Assign without spaces around equals |
| "${name}" | Expand scalar without splitting |
| ${name:-default} | Default when unset or empty |
| printf '%s\n' "$name" | Fixed format, append newline |
| set -- a b | Replace positional parameters |
| shift | Remove first positional argument |
| IFS=, read -r a b | Read comma-separated fields; no backslash escapes |
| declare -i n=2 | Integer attribute |
| declare -a arr | Indexed array |
| declare -A map | Associative array (Bash 4+) |
| arr=(a "b c") | Two elements |
| "${arr[0]}" | Index zero |
| "${arr[@]}" | Separately expanded elements |
| "${#arr[@]}" | Number of assigned elements |
| "${!arr[@]}" | Assigned indexes or keys |
| arr+=("d") | Append |
| unset 'arr[0]' | Remove index, preserve other indices |

Prefer Bash over sh for array syntax. GNU references: [Bash manual](https://www.gnu.org/software/bash/manual/), [chmod](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html).

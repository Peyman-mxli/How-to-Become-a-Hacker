# Command reference — Input and output
| Syntax | Meaning |
|---|---|
| read -p 'Prompt: ' opt | Interactive terminal prompt; read line |
| IFS= read -r line | Preserve whitespace and backslashes |
| read -s / -t N | Suppress terminal echo / timeout |
| read -n N / -a arr / -u FD | Character limit / array / descriptor |
| case word in ... esac | Pattern dispatch |
| pattern) commands ;; | Branch and terminator |
| *) | Default pattern (unquoted) |
| echo -e / printf | Escape interpretation / predictable formatted output |
| > file / >> file | Truncate / append stdout |
| < file / 2> file | File input / stderr output |
| 2>&1 | Duplicate current stdout for stderr |
| pipe (single vertical bar) | stdout to downstream stdin |
| tee file / tee -a file | Copy stdin to stdout and file / append |
| tee -- file | End option parsing |
| $(command) | Capture stdout, strip trailing newlines |
| set -o pipefail | Return rightmost nonzero pipeline status |
| PIPESTATUS | Array of previous pipeline statuses |
| cat file1 file2 | Concatenate content |
| host DOMAIN | Source DNS lookup; static review only |
| whois IP | Source allocation-record lookup; not executed |
| grep -E 'NetRange\|CIDR' | Filter matching text |
| cut -d ' ' -f4 | Fourth field using literal space delimiter |
| awk '{print $2}' | Print second awk field |
| prips CIDR | Source IPv4 range enumeration; not executed |
| mktemp -d | Create private temporary directory |
| bash -n file.sh | Syntax check |
Use authorized scope and local fixtures. [GNU Bash manual](https://www.gnu.org/software/bash/manual/) · [GNU tee](https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html).

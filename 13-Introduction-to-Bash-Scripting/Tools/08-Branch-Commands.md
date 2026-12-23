# Command reference — Branches
| Syntax | Meaning |
|---|---|
| if command; then ...; else ...; fi | Branch on command status |
| elif | Additional if branch |
| ((n>10)) | Arithmetic predicate |
| case "$word" in ... esac | Match word against patterns |
| pattern) commands ;; | Execute branch and stop case |
| *) | Default wildcard |
| "*") | Literal asterisk |
| ?) | One-character pattern |
| [0-9]) | Single digit in C locale |
| *.txt) | Text suffix pattern |
| q\|Q) | Alternative patterns |
| ;& | Bash 4+: execute next body |
| ;;& | Bash 4+: retest next patterns |
| A && B | Execute B only if A succeeds |
| IFS= read -r -p 'Prompt: ' opt | Read line with preserved boundaries |
| exit N / return N | End script / function with status |
| $? | Capture immediate prior status |
| printf '%s\n' message >&2 | Write diagnostic to stderr |
| bash -n file.sh | Syntax-only check |
See [GNU Bash conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html).

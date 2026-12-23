# Chapter 2 — Special parameters and exit status
`$#` counts, `"$@"` preserves boundaries, `"$*"` joins, `$0` identifies invocation, `$$` returns shell PID, `$?` captures latest foreground status, `$!` is last background job PID, `$-` reports flags. BASH_PID is not the correct Bash variable; BASHPID reports the current Bash process and can differ from $$ in a subshell.

```bash
set -- "blue team" "" "*"
printf '<%s>\n' "$@"
printf '<%s>\n' "$*"
false
status=$?
printf 'status=%s\n' "$status"
```
Expected: <blue team>, <>, <*> on separate lines; joined output <blue team  *> (two spaces before *), then status=1. Capture status immediately: printf itself changes $?. With no arguments, quoted $@ supplies no arguments; printf may still emit a line because its format requests a value. Use a for loop to count iterations accurately.
```bash
if true; then printf 'success\n'; fi
false | true
printf 'pipeline=%s\n' "$?"
( set -o pipefail; false | true; printf 'pipefail=%s\n' "$?" )
```
Expected pipeline=0 and pipefail=1. A subshell confines pipefail to the demonstration. Do not assume all nonzero statuses mean the same thing. Use documented command-specific meanings, especially grep's no-match vs error.

[GNU special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)

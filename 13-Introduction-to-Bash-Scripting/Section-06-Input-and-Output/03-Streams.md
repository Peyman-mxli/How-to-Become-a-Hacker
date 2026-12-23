# Chapter 3 — File descriptors and pipes
stdin=0, stdout=1, stderr=2. Shell redirection modifies destinations before command executes. > truncates or creates file; >> appends, < supplies input. 2> redirects errors only. Descriptor duplication 2>&1 directs stderr wherever stdout points at that moment.
```bash
( printf 'out\n'; printf 'err\n' >&2 ) > combined.txt 2>&1
cat combined.txt
```
Expected out then err. Reverse order 2>&1 > combined.txt leaves stderr on original stdout (normally terminal) while file contains out. Use only a temporary fixture when experimenting, never overwrite production logs. A pipe connects stdout to stdin, not stderr by default. Bash |& merges stderr with stdout to downstream, with its own redirection rules. A direct pipe does not preserve a copy unless you add tee.
Default status of pipeline is last command; false | true returns 0. With `set -o pipefail` in a subshell it returns 1. `false | true; printf '%s\n' "${PIPESTATUS[@]}"` shows 1 then 0 because expansions happen before printf. Store array immediately if needed. A grep no-match status can be expected, so classify rather than blindly fail. Group related output deliberately. Keep stdout machine-readable and errors on stderr when processing structured data.
[GNU redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html) · [Pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html)

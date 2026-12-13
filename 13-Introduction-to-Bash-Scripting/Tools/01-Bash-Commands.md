# Command reference
| Syntax | Meaning |
|---|---|
| bash script.sh | Explicit Bash interpreter |
| sh script.sh | POSIX shell, not necessarily Bash |
| ./script.sh | Direct execution using shebang |
| chmod u+x FILE | Owner execute permission |
| bash -n FILE | Syntax check |
| $# / $1 / $0 / $? | Count / first argument / name / last status |
| $(command) | Capture stdout |
| grep / awk / cut / tr | Filter, field processing, transform |
| tee -a FILE | Append and display |
| > /dev/null 2>&1 | Discard both output streams |
| read -r -p | Prompt and read |
| case / ;; / esac | Pattern branches |
| && | Run next on success |
| host / whois / prips / ping | DNS / registration / range listing / reachability |
See offline lab. No real target probing.
# Chapter 1 — Reading input
read consumes stdin unless a descriptor is selected. By default a line is split according to IFS into named variables; remaining words go to the final variable. read -r disables backslash escaping. IFS= read -r line preserves leading/trailing spaces. -p emits terminal-only prompt (no newline), -s disables terminal echo, -n N reads up to N chars, -t seconds bounds waiting (terminal/pipe/special file, not regular files), -a assigns array, -u FD chooses descriptor. No argument uses REPLY. EOF may produce partial text but failure status; decide whether it is acceptable.
```bash
printf '%s\n' '  blue team\audit  ' | (
    if IFS= read -r label; then
        printf '<%s>\n' "$label"
    else
        printf 'Input failed\n' >&2
    fi
)
```
Expected <  blue team\audit  >, with spaces and backslash preserved. Subshell keeps local variable state contained; a pipeline read generally does not update parent-shell variables. Use input redirection to read from file or process substitution if parent variable is needed. 
If read is successful but input is empty, count/content validation must still occur. For noninteractive services do not hang waiting for approval; require explicit flags or fail closed, log decisions not sensitive input. For secrets, -s only hides terminal echo, not environment, process memory or subsequent logs. Use secure secret handling separately.
[GNU read builtin](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)

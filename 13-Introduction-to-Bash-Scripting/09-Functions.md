# 09 — Functions

[Module index](README.md) | [Expanded classroom](Section-09-Functions/README.md) | [Command reference](Tools/09-Function-Commands.md) | [Offline simulator](Assets/09-Functions.html)

## Objectives and prerequisites
Use existing Bash on Linux or WSL2. No installation or live host required. Learn reusable command blocks, function definitions and calls, argument boundaries, scope, exit status, stdout and command substitution. All original practical examples are offline.

![Eight function concepts](Assets/09-Functions.svg)

## 1. Definition and invocation
Functions group commands under a name, making scripts easier to maintain and test. Reuse removes duplication but functions should still have clear inputs, outputs and responsibilities.
```bash
function greet {
    printf 'Hello, learner!\n'
}
greet
greet() {
    printf 'Hello again!\n'
}
greet
```
Expected two greetings. The first syntax uses Bash's function keyword, the second is portable POSIX-style syntax. Parentheses are syntax, not a list of formal parameters. Braces delimit a command group; a newline or semicolon must precede the closing brace. The definition must execute before the first call, but it need not be at the top of the file. A function can refer to another function defined later if that second definition executes before invocation. Ordinary functions execute in the current shell, not automatically a child process. External commands inside can create processes; pipelines and ordinary command substitution may execute in subshells.

## 2. Source CIDR function (static analysis)
The source network_range function uses the caller's ipaddr variable rather than explicit arguments. It loops over its unquoted expansion, requests registration data twice per address, filters NetRange/CIDR, appends matching lines to CIDR.txt with tee, extracts a second whitespace-delimited field using awk and stores prips output in cidr_ips. echo -e displays a heading and captured netrange. The variables ip, netrange, cidr and cidr_ips are not declared local. This creates coupling and overwrites visible caller variables; successive iterations can overwrite the final stored range. Registry output formats vary, may contain multiple ranges, and registration data is not proof of authorization. tee inside command substitution writes to the file but captures stdout, not live terminal output. A failed upstream command can be masked by the last pipeline stage or final echo; verify each step and explicit status. Unquoted splitting and globbing can introduce unintended arguments, and expansion of large ranges can consume memory. Prefer explicit inputs, arrays, bounded validation, a single structured data source and separate scope checks. Source menu option 3 calls network_range && ping_host sequentially; second runs only on first returning zero. Option 2 may depend on prior state. Quoted "*" matches a literal asterisk, not a fallback. No source network operations are executed here.

## 3. Arguments
```bash
print_pars() {
    printf '%s\n' "$1" "$2" "$3"
}
one='First parameter'
two='Second parameter'
three='Third parameter'
print_pars "$one" "$two" "$three"
```
Expected each parameter on its own line (unlike source echo, which displays one line). Function $1, $2 etc. refer to its current arguments; ${10} is argument ten. $# is the count, "$@" preserves argument boundaries including empty arguments, "$*" joins into a single string using the first IFS character (space by default). $0 remains the script/shell name, not the function. Bash FUNCNAME provides call-stack names. On return, caller positional parameters are restored. Use a count check before dereferencing required parameters, especially with nounset. Unquoted echo $1 $2 $3 in the source loses argument boundaries and can expand wildcard filenames. printf with a fixed format avoids echo option and escape ambiguity.

## 4. Scope
```bash
name=Original
change_name() { local name=Modified; printf '%s\n' "$name"; }
change_name
printf '%s\n' "$name"
```
Expected Modified then Original. Without local the assignment modifies the visible variable in the caller's scope (often global). Bash uses dynamic scoping: a nested callee can access a caller's local variable. local shadows an outer value for the duration of the call; declare inside a function also creates a local by default. It is not a security boundary. Export is separate: it controls the environment inherited by external commands. Ordinary command substitution runs in a subshell, so changes to shell variables there generally do not persist in the caller.

## 5. Status versus output
```bash
given_args() {
    printf 'Number of arguments: %s\n' "$#"
    if (( $# < 1 )); then return 1; fi
    return 0
}
given_args
printf 'Function status code: %s\n' "$?"
given_args argument
printf 'Function status code: %s\n' "$?"
content=$(given_args argument)
printf 'Content: %s\n' "$content"
```
Observed equivalent source output: count 0/status 1; count 1/status 0; captured text Number of arguments: 1. return stops the function, exit stops the current shell. No explicit return means last command's status. return carries an integer status (low eight bits), not an arbitrary string; return 256 becomes zero in Bash. $? is overwritten by the next command. Capture it immediately. stdout can carry data, stderr diagnostics, and status success/failure. $(...) strips trailing newlines. A standalone assignment with command substitution takes the status of the last substitution; local result=$(...) may mask that status, so declare first and assign separately.
```bash
if content=$(given_args argument); then
    printf '%s\n' "$content"
else
    rc=$?
    printf 'Failed: %s\n' "$rc" >&2
fi
```

| Status | Meaning/convention |
|---|---|
| 0 | success |
| 1 | general failure convention |
| 2 | incorrect builtin usage convention |
| 126 | found but cannot execute |
| 127 | command not found |
| 128 | no universal invalid-exit meaning; nonnumeric exit in Bash commonly yields 2 |
| 128+n | fatal signal n convention |
| 130 | SIGINT (often Ctrl+C), if termination occurs |
| 255 | valid nonzero status; not uniquely out of range |
 
Status is limited to 0–255 when observed by shell; numeric values can wrap. Signal and application conventions are not universal error descriptions. A function's failure does not necessarily terminate a script. Handle explicitly; errexit has conditional exceptions.

## 6. Practical design
Use small functions, explicit arguments, local temporaries, fixed printf formats, separate diagnostic stream and intentional status. Avoid eval, unintended variable changes and commands selected by arbitrary input. In UniTrack a mock local validation function can check a fixture and return a status without changing production. Test no arguments, empty arguments, spaces, literal glob, failure propagation and dynamic scope. See the two offline scripts and testing guide.

## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

## Questions and Answers
No mandatory question or graded practical appears in the supplied section. +15 displayed; earned XP and HTB completion not verified. Optional scripts tested in isolated Bash 5.2.37; no learner-side changes or network operations.

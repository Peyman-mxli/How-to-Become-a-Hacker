# Chapter 1 — Definition, invocation and reuse
A shell function is a named command group. The shell parses a definition and registers the name without executing its body. Call it later as an ordinary command. Bash supports function name { commands; } and name() { commands; }. Use the latter for POSIX-style portability, but Bash-specific body syntax still requires Bash.
```bash
header() { printf '%s\n' '=== Local report ==='; }
report() { header; printf 'Ready\n'; }
report
report
```
Expected two identical reports. Parentheses do not declare typed parameters. A semicolon or newline before } is required. Define dependencies before the execution path calls them; the source's advice to put definitions at the top is organizational, not mandatory. A direct call executes in the current shell. A function can be redefined and can shadow a command name; use type -a name to inspect resolution, declare -f name to inspect the Bash definition. Use a distinctive name. Avoid unexpected side effects, global state and name collisions.
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

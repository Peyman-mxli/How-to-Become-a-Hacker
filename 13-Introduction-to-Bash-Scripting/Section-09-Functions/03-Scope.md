# Chapter 3 — Global, local and dynamic scope
Ordinary direct function calls share the shell's variable environment. A plain assignment modifies the nearest visible binding; if none exists, it creates a global shell variable. local creates a binding in the current function and shadows a same-named outer binding. Dynamic scope means a called function sees its caller's local variable.
```bash
label=global
inner() { printf 'inner=%s\n' "$label"; }
outer() { local label=local; inner; }
outer
printf 'after=%s\n' "$label"
```
Observed inner=local, after=global. declare inside a function is local by default; declare -g explicitly targets global scope in supported Bash versions. local is not a security boundary; descendants can access visible variables. Exported variables are a different concept: external processes inherit environment values, not arbitrary shell-local bindings. Avoid leaking secrets through environment or debug output. Ordinary command substitution isolates shell state:
```bash
v=old
f() { v=new; printf 'result\n\n'; }
x=$(f)
printf 'v=%s x=<%s>\n' "$v" "$x"
f >/dev/null
printf 'direct v=%s\n' "$v"
```
Observed v=old x=<result>, then direct v=new. Captured trailing newlines removed. Redirection alone does not create a subshell.
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

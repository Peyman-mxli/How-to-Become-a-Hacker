# Field guide — Scope and status testing
Build a matrix for zero arguments, empty argument, whitespace, literal wildcard, ten arguments, global/local same-name bindings, nested calls, direct calls versus command substitution, and intentional failures. Use bash -n for syntax only; run benign fixtures for behavior. Capture status immediately and assert both data and status. For shell pipelines, pipefail changes pipeline status but does not replace explicit checks. A function that ends with a successful logger can obscure failure; return the intended code. Do not rely on errexit in if/AND contexts. Test command resolution using type -a and declare -f. Use local result on one line, then if result=$(operation); on another. Never claim real scope or authorization was tested by a synthetic fixture.
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

# Chapter 2 — Argument boundaries and validation
Function calls receive their own positional parameters and restore the caller's parameters afterward. A function may accept zero or more arguments; it does not declare formal parameters in its definition. $0 stays the script name, $1 through $9 are first nine, ${10} is tenth, $# counts, "$@" expands to separate arguments, "$*" joins by first IFS character. FUNCNAME is Bash-specific.
```bash
show() {
    local item
    printf 'count=%s\n' "$#"
    for item in "$@"; do printf '<%s>\n' "$item"; done
}
show 'two words' '' '*'
```
Expected count=3 and <two words>, <>, <*>. Quoting preserves spaces, empty strings and literal glob symbols. The source unquoted echo example may look correct for simple values while losing boundaries. Check (( $# == 3 )) or [ "$#" -eq 3 ] before using three required arguments; return 2 if the usage contract fails. Use "${1-}" for optional values with nounset. shift changes only current positional parameters. Never use eval to interpret argument text; validate actual format independently. Avoid assuming a syntactically valid IP means permission.
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

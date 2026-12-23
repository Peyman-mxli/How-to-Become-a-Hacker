# Chapter 1 — Arguments and execution
## Model
A program receives an ordered list of strings from its caller. Whitespace separates unquoted words in source; quotes protect spaces in one word. The shell removes syntactic quotation marks before invoking the script. An empty quoted string is a real argument. Bash uses $0 for invocation name and $1 onward for input; $# counts only input. There is no nine-argument limit. Operating-system argument size limits still apply.

## Procedure
Create a file with Bash shebang and `printf 'First: <%s>\n' "${1-}"`. Run `bash file.sh "blue team" ""`: output First: <blue team>. Run it with no input: first expands to an empty default. The hyphen in ${1-} supplies a default only when unset; ${1:-fallback} also defaults empty text. Use $# to distinguish absent from empty.

```bash
set -- a b c d e f g h i j
printf '%s\n' "${10}"
shift 2
printf '%s\n' "$1"
```
Illustrative output j then c. set -- replaces positional input; shift 2 discards first two and renumbers. Run inside a child Bash, because set -- changes the current shell's positional parameters. $0 is not reassigned by set --.

## Execution modes
chmod +x file.sh sets execute permission (subject to symbolic mode/umask rules); chmod u+x specifically grants owner execute. ./file.sh needs execute access and workable interpreter. bash file.sh needs read access. bash -n file.sh checks parsing without running commands. source file.sh instead executes in the current shell and can change its variables/options; avoid sourcing unknown scripts. For WSL, keep files under the Linux home directory when Linux permissions matter; Windows-mounted files can have different semantics. Check CRLF if the interpreter path ends in an invisible carriage return. No elevated access needed.

[GNU positional parameters](https://www.gnu.org/software/bash/manual/html_node/Positional-Parameters.html)

# Chapter 3 — Variables, quoting and IFS
Name identifiers using letters/underscore followed by letters, digits or underscore. Assignment uses no spaces around =. RHS expansion in a simple assignment does not undergo word splitting or globbing. Braces separate parameter names from adjacent letters. Shell variables are not automatically exported to child processes; export makes them part of a child's environment. readonly prevents reassignment in the current shell. Never use environment variables or command-line flags as a guaranteed secret store.

```bash
label="blue team"
printf '%s\n' "$label"
printf '%s\n' '$label'
printf '%s\n' "${label}_notes"
printf '<%s>\n' $label
```
Expected blue team, literal $label, blue team_notes, then <blue> and <team>. The final unquoted expansion is intentionally unsafe for arbitrary data. If it contains glob patterns, path expansion may follow splitting. Quoting prevents both. Single quotes are literal; double quotes still allow expansion. Backslash can escape one character; quoting rules differ inside double quotes.

IFS demonstration:
```bash
IFS=, read -r first second <<< 'blue team,archive'
printf '<%s>\n' "$first" "$second"
```
read consumes the here-string line; -r disables backslash escape processing; temporary IFS comma defines field splitting. Expected <blue team> and <archive>. IFS is not a full CSV parser and cannot handle CSV quoting/embedded newlines. Use a real parser for structured CSV. Default IFS whitespace is space/tab/newline. Changing global IFS can subtly break later commands, so scope it.

Parameter defaults: ${name:-fallback} for missing or empty; ${name-fallback} for missing only; ${#name} length (characters in current locale); ${name:?message} fails with message when missing/empty. Do not interpret external data with eval. Bash integer arithmetic accepts expressions, not just decimal literals; validate trusted digit ranges first.
[GNU word splitting](https://www.gnu.org/software/bash/manual/html_node/Word-Splitting.html) · [Parameter expansion](https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html)

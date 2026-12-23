# Chapter 1 — Strings, ASCII and matching
Bash strings are ordinary text parameters. [ is a command, so quote variable operands to preserve argument boundaries. [[ is shell syntax, avoids split/glob expansion on operands, and supports glob patterns on the right of == and !=. Use = for portable test. Empty is checked with -z, nonempty -n; neither trims whitespace. Under nounset use ${name-} for optional unset values.

```bash
label="daily backup"
needle=backup
[[ "$label" == "daily backup" ]] && printf 'exact\n'
[[ "$label" == *"$needle"* ]] && printf 'contains\n'
[[ -z "" ]] && printf 'empty\n'
[[ -n " " ]] && printf 'space is nonempty\n'
```
Expected four lines: exact, contains, empty, space is nonempty. The stars match any number of chars; the quoted needle is literal even if it includes *. Do not quote the entire pattern when intentional globbing is needed. For regular expressions, `[[ $label =~ ^daily[[:space:]] ]]` checks the prefix with regex syntax. A regex stored in a variable is normally expanded unquoted on RHS; quoting makes it literal. An invalid regex can return 2.

ASCII is 7-bit, decimal 0–127. A=65, a=97, NUL=0, DEL=127. NUL is a C string sentinel, not a generic string terminator in every representation; Bash variables cannot preserve embedded NUL. `man ascii` uses a locally available manual; q exits. `LC_ALL=C bash -c '[[ A < a ]]; printf "%s\n" "$?"'` prints 0. [[ lexical ordering uses current locale; ASCII values alone do not describe all Unicode comparisons. Do not use lexical operators for numbers. Use [ with escaped < or > only where Bash compatibility is known; bare operators are shell redirections.
[GNU conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)

# Chapter 2 — Numeric tests
Use -eq/-ne/-lt/-le/-gt/-ge for integer comparison. These stand for equal, not equal, less, less/equal, greater, greater/equal. [ is test with each token as an argument; [[ numeric operators evaluate arithmetic expressions. (( )) is Bash arithmetic and returns success when expression is nonzero. Arithmetic is fixed-width integer, not decimal floating point.

```bash
count=10
[ "$count" -gt 2 ] && printf 'numeric greater\n'
( LC_ALL=C; [[ "$count" < 2 ]] && printf 'lexical smaller\n' )
(( count >= 10 )) && printf 'threshold reached\n'
```
Expected numeric greater, lexical smaller, threshold reached. Lexical ordering compares characters instead of numeric magnitude. For user-provided bounded positive decimal, validate before arithmetic:
```bash
n=${1-}
if [[ ! $n =~ ^(0|[1-9][0-9]{0,5})$ ]]; then
    printf 'Expected 0 to 999999\n' >&2
    exit 2
fi
if (( n >= 100 )); then printf 'threshold reached\n'; else printf 'below threshold\n'; fi
```
The regex prevents whitespace, arbitrary expressions, leading-zero octal surprises and oversized values. This specific policy is for nonnegative integers only; signed or larger inputs need a different validator. Do not use unvalidated text in arithmetic (including array indices). A [ test with nonnumeric operand may error; a Bash arithmetic expression may interpret text as variable names. Count $# is already a safe integer. For floats use a suitable numeric tool with explicit validation; not needed here.
[GNU conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)

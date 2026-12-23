# Field guide — Safe integer calculations
Validate user-provided integer text before evaluating. Bash variables in arithmetic may be parsed as expressions. Use explicit bounded canonical decimal validation; do not use eval.
```bash
a=${1-}
b=${2-}
if [[ ! $a =~ ^(0|[1-9][0-9]{0,5})$ || ! $b =~ ^(0|[1-9][0-9]{0,5})$ ]]; then
    printf 'Use integer operands 0..999999\n' >&2; exit 2
fi
if (( b==0 )); then printf 'Zero divisor\n' >&2; exit 2; fi
printf 'quotient=%s remainder=%s\n' "$((a/b))" "$((a%b))"
```
The regex bounds magnitude and avoids leading octal zeros; the guard excludes division by zero. This policy accepts nonnegative integers only; signed inputs need a separate range validator. Bash fixed-width values can silently overflow; limits should account for intermediate products too. Decimal fractions require a suitable numeric library or tool. Prefer assignment arithmetic for counters when errexit is active; a zero-valued (( )) returns 1 even if it updated a variable. Test boundary inputs 0,1,999999, empty, 08, text and zero divisor. No installation required. [GNU Bash arithmetic](https://www.gnu.org/software/bash/manual/html_node/Shell-Arithmetic.html).

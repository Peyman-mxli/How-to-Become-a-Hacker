# Command reference — Arithmetic
| Syntax | Meaning |
|---|---|
| $((a+b)) | Integer expansion addition |
| $((a-b)) / $((a*b)) | Subtract / multiply |
| $((a/b)) / $((a%b)) | Integer quotient / signed remainder |
| $((a**b)) | Exponentiation |
| ((x++)) / ((x--)) | Postfix update, old expression value |
| ((++x)) / ((--x)) | Prefix update, new value |
| ((x+=n)) / ((x-=n)) | Compound update |
| x=$((x+1)) | Assignment update |
| ((x>0)) | Arithmetic predicate |
| $? | Immediate last command status |
| ${#var} | Scalar character length |
| ${#arr[@]} | Assigned array element count |
| printf '%s' "$var" | Output without appended newline |
| wc -m / wc -c | Characters / bytes |
| 10#08 | Explicit decimal constant |
| declare -i n | Integer attribute; validate before assignment |
| ping -c 2 HOST | Source example: two ICMP probes; not run in this lesson |
| > /dev/null 2>&1 | Discard stdout then route stderr to same destination |
| bash -n file.sh | Syntax-only check |
| bash --version | Interpreter version |
[GNU Bash manual](https://www.gnu.org/software/bash/manual/).

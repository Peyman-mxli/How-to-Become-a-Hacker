# Chapter 1 — Integer arithmetic
Bash uses fixed-width signed integers. The seven lesson operations are +, -, *, /, %, postfix ++ and --. More operators exist, including ** (exponentiation), += and -= (compound assignment). No intrinsic fractional arithmetic; division truncates toward zero, remainder preserves the dividend sign. Zero divisor causes error; overflow is not checked.
```bash
printf '%s\n' "$((8+3))" "$((8-3))" "$((8*3))" "$((8/3))" "$((8%3))"
printf '%s\n' "$((-8/3))" "$((-8%3))"
printf '%s\n' "$((2+3*4))" "$(((2+3)*4))" "$((2**3))"
```
Expected 11,5,24,2,2; -2,-2; 14,20,8 (one line each). Multiplicative operators precede additive; parentheses group. A nonnegative count n divided by positive d is decomposed as n=d*q+r where 0<=r<d. Parity uses n%2 == 0, even for negative integers. 
Numeric bases: 0x10 is hex 16; 010 is octal 8; 10#08 is decimal 8. Never apply base conversion or arbitrary arithmetic directly to uncontrolled input. Validate bounded decimal strings first. Large values can silently overflow; keep input limits consistent with the largest operation. Use a suitable numeric library for large exact or fractional values.
[GNU Bash arithmetic](https://www.gnu.org/software/bash/manual/html_node/Shell-Arithmetic.html)

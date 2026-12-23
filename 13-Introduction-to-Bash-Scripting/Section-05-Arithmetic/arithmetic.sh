#!/bin/bash
a=12
b=5
printf 'sum=%s\ndifference=%s\nproduct=%s\nquotient=%s\nremainder=%s\n' "$((a+b))" "$((a-b))" "$((a*b))" "$((a/b))" "$((a%b))"
printf 'precedence=%s\ngrouped=%s\n' "$((2+3*4))" "$(((2+3)*4))"
n=3
((n++))
rc=$?
printf 'post=%s status=%s\n' "$n" "$rc"
((++n))
rc=$?
printf 'pre=%s status=%s\n' "$n" "$rc"
label="blue team"
printf 'length=%s\n' "${#label}"
n=0
((n++))
rc=$?
printf 'zero-post=%s status=%s\n' "$n" "$rc"

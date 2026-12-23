# Chapter 5 — Optional offline lab
Prerequisites: Bash and GNU coreutils available; no installation, sudo or live target. In this classroom directory:
1. `bash -n arithmetic.sh && bash -n counters.sh` — syntax validation for each.
2. `bash arithmetic.sh` — expect sum=17, difference=7, product=60, quotient=2, remainder=2, precedence=14, grouped=20, post=4 status=0, pre=5 status=0, length=9, zero-post=1 status=1. Check each line.
3. `bash counters.sh` — fixed statuses, default 0 1 0 2, expect success=2 non-success=2 total=4 percent=50.
4. `bash counters.sh 0 0 1` — success=2 non-success=1 total=3 percent=66 (truncation).
5. `bash counters.sh invalid` — error and status 2, no network. Immediately check `echo $?`.
6. `bash -c 'printf "%s\n" "$((-7/2))" "$((-7%2))"'` — -3, -1.
7. `bash -c 'n=0; ((n++)); r=$?; printf "%s %s\n" "$n" "$r"'` — 1 1. Mutation succeeded despite false expression status.
8. `bash -c 'v="blue team"; printf "%s\n" "${#v}"; printf "%s\n" "$v" | wc -c'` — 9,10.
9. `bash -c 'n=0; if (( n==0 )); then printf "skip division\n"; else printf "%s\n" "$((10/n))"; fi'` — skip division.
No persistent files created; cleanup unnecessary.

## Original review and answers
- What is 19%6? 1.
- What is 19/6? 3, not 3.1667.
- What is -19%6? -1.
- What differs between $((...)) and ((...))? Text substitution versus command/status.
- Why can x++ return status 1 after incrementing x from 0? Postfix result is the old numeric value 0.
- Which operation counts bytes? wc -c.
- Why guard the percent denominator? Division by zero errors.
- Does nonzero ping status prove offline? No.
- Why is the source while not retrying? stat decreases in both branches from 1 to 0.
No mandatory HTB assessment in this section.

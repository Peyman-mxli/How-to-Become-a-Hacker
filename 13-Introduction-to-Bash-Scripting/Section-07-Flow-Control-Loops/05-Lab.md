# Chapter 5 — Optional offline loop lab
Prerequisites Bash, GNU base64, sed and wc; no sudo, live host or installation. Work in classroom directory.
1. `bash -n loops.sh && bash -n encoding.sh` confirms parsing.
2. `bash loops.sh` — expected FOR=<daily report>, FOR=<archive>, FOR=<>; WHILE=1,2,3; UNTIL=1,2,3; CONTROL=1,3; four PAIR lines.
3. `bash encoding.sh` — independent data abc, three iterations with newline-free printf and GNU -w 0; lengths 4,8,12, final text V1ZkS2FnPT0= (check actual script output below). The original lab fixture has no secret or challenge answer.
4. `bash -c 'for ((i=1;i<=3;i++)); do printf "%s\n" "$i"; done'` — 1,2,3.
5. `bash -c 'n=3; until ((n>=3)); do printf "unexpected\n"; done; printf "zero iterations\n"'` — zero iterations.
6. `printf 'a\nb\n' | (while IFS= read -r line; do printf "<%s>\n" "$line"; done)` — <a>, <b>.
7. `printf '%s\n' 'red red blue' | sed 's/red/green/g'` — green green blue. The s operation replaces every matching occurrence in a line with g.
8. `bash -c 'v=abc; printf "%s" "$v" | wc -c; printf "%s\n" "$v" | wc -c'` — 3,4. Newline changes byte count.
No persistent files or network actions. No cleanup needed.
## Review questions
- For quoted array with one empty entry, does it iterate? Yes, once.
- Is until executed while true? No, while false.
- What does continue skip? Remainder of current iteration.
- Why can exact-equality stopping fail? Increment can overshoot.
- Is Base64 encryption? No.
- What does sed s/x/y/g do? Replace every matching x on each line with y.
- Why distinguish wc -c and stored variable length? Output stream may add newline, and byte/character counts differ.
- Is -pass pass:value the salt? No, it selects a passphrase source.
No exact private assessment solution included.

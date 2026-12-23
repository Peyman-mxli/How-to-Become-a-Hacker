#!/bin/bash
items=("daily report" archive "")
for item in "${items[@]}"; do printf 'FOR=<%s>\n' "$item"; done
n=0
while ((n<3)); do n=$((n+1)); printf 'WHILE=%s\n' "$n"; done
n=0
until ((n>=3)); do n=$((n+1)); printf 'UNTIL=%s\n' "$n"; done
for n in 1 2 3 4 5; do
    if ((n==2)); then continue; fi
    if ((n==4)); then break; fi
    printf 'CONTROL=%s\n' "$n"
done
for a in daily weekly; do
    for b in summary details; do printf 'PAIR=%s/%s\n' "$a" "$b"; done
done

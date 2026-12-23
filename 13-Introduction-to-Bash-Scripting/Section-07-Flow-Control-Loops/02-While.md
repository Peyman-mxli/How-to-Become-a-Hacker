# Chapter 2 — While and progress
while runs as long as its test command returns 0. With an initial false test, body never runs. A counter, successful read or condition can provide progress. For a bounded sequence:
```bash
count=0
while ((count<3)); do
    count=$((count+1))
    printf 'step=%s\n' "$count"
done
```
Expected step=1,2,3. Assignment arithmetic avoids accidental exit status 1 under errexit. For line input:
```bash
printf 'first\nlast' | (
    while IFS= read -r line || [[ -n $line ]]; do
        printf '<%s>\n' "$line"
    done
)
```
Expected <first> and <last> including unterminated final line. A subshell isolates read variables. A pipeline may execute loop in subshell; redirect a file into loop when parent state is needed. Don't loop on an input error forever; distinguish EOF, timeouts and errors when policy requires.
Source stat starts 1 and is decremented in both branches, so while executes once per host. Non-success ping could be filtered/error rather than offline. Robust automation has a finite bound, clear failure path and cancellation; no network activity in examples.
[GNU loops](https://www.gnu.org/software/bash/manual/html_node/Looping-Constructs.html)

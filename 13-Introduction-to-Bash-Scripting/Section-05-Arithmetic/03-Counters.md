# Chapter 3 — Counters and status-based summaries
Maintain explicit initial values. For a fixed fixture of status codes (0,1,0,2), count successes, non-successes and total. Status meanings depend on the command; do not treat every nonzero as unreachable. 
```bash
success=0
failure=0
total=0
for rc in 0 1 0 2; do
    if (( rc == 0 )); then
        success=$((success+1))
    else
        failure=$((failure+1))
    fi
    total=$((total+1))
done
printf '%s successful / %s total\n' "$success" "$total"
```
Expected 2 successful / 4 total. Invariant total=success+failure. For zero inputs total=0: do not calculate percent with a zero denominator. Otherwise multiply before division: 100*success/total (integer truncation); avoid overflow for large counters.
The source CIDR fragment resets stat per address and decrements it in both branches, allowing one while iteration per address. This is not a retry loop. A command using ping -c 2 requests two probes; its output is redirected to /dev/null using stdout redirection followed by 2>&1. No ICMP reply is not proof that a host is offline; command errors and filtering must be distinguished. Source only reviewed statically. In real code use direct if-command checks for status and make the authorization boundary explicit. Our simulator never performs network I/O.
[GNU redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)

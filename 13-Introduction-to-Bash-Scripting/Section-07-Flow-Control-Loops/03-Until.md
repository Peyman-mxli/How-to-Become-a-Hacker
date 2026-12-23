# Chapter 3 — Until and stopping conditions
until is the inverse test of while: body runs while the test status is nonzero. Stop once true (status 0). It checks first; if initially true, zero iterations.
```bash
counter=0
until ((counter>=3)); do
    counter=$((counter+1))
    printf '%s\n' "$counter"
done
```
Expected 1,2,3. >= tolerates overshooting threshold for increasing counter; == can become impossible to reach if step skips value. The equivalent while condition is counter<3. The supplied lesson uses equality at 10 with unit increments; valid there. For potentially transient actions use bounded attempts and explicit classification of nonzero statuses rather than until command forever. A local readiness fixture can use a count instead of sleeping or contacting a service. 
```bash
attempt=0
until ((attempt>=3)); do
    attempt=$((attempt+1))
    printf 'Simulated attempt %s\n' "$attempt"
done
```
No actual retry or scan. Avoid busy loops; if real polling is authorized, stop on timeout, permanent error or cancellation.
[GNU looping constructs](https://www.gnu.org/software/bash/manual/html_node/Looping-Constructs.html)

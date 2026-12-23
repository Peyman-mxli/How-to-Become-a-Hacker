# Field guide — Array data modeling
Use indexed arrays for ordered checklist tasks, associative arrays for keyed configuration and scalar variables for single values. A local deployment review can represent each item independently:
```bash
checks=("Review environment" "Check migrations" "Inspect health logs")
for check in "${checks[@]}"; do
    printf 'TODO: %s\n' "$check"
done
```
Expected three TODO lines, preserving spaces. This only prints a checklist; no deployment is performed. For key-value metadata on Bash 4+, `declare -A labels=([environment]=test [owner]=local)` stores nonsecret strings. Map keys have no defined iteration order. Use an indexed sequence when order matters.

Use ${#array[@]} for assigned element count, ${!array[@]} for keys, ${array[index]} for a value. Avoid serializing an array to a single space-separated scalar if entries may contain spaces. For interchange, select a structured format and parser; arrays live in the current shell, not in ordinary environment variables. For a line-oriented file, mapfile -t can read one line per element; a line is not an arbitrary filename record when names contain newlines. Never publish private endpoints or secrets. Test missing and empty elements separately; for sparse arrays iterate assigned indexes. Original practice: append a fourth checklist entry, remove one, then print the actual indexes. No system changes required.
[GNU arrays](https://www.gnu.org/software/bash/manual/html_node/Arrays.html)

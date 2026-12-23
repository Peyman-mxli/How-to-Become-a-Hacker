# Chapter 4 — Array semantics
An indexed Bash array is a collection keyed by nonnegative integer indices. A compound assignment splits syntactic unquoted words; each quoted phrase is a unit. Index zero is first when initialized as a dense list. Array elements are strings; Bash 4+ associative arrays use string keys. Bash arrays are not POSIX sh, and cannot be exported as ordinary environment arrays.

```bash
items=("daily backup" archive "")
items[7]=audit
printf 'count=%s\n' "${#items[@]}"
printf 'indices: %s\n' "${!items[*]}"
for i in "${!items[@]}"; do
    printf '%s=<%s>\n' "$i" "${items[i]}"
done
```
Expected count=4, indices 0 1 2 7, values daily backup, archive, empty, audit. The length is number of assigned entries, not greatest index plus one. Do not iterate 0..length-1 for a sparse array. Append with items+=("new entry") creates the next index beyond the current maximum, which would be 8. unset 'items[1]' removes only that index, without renumbering. Quote the unset operand to protect brackets from glob expansion. Missing and empty differ: use ${items[3]-missing} or test whether an index is set.

```bash
declare -A ports=([http]=80 [https]=443)
printf '%s\n' "${ports[https]}"
```
The -A attribute declares associative mode; the named key selects 443. Order is not guaranteed. For user-controlled keys and indices, validate against allowed strings or bounded digits before subscripting; avoid arithmetic expressions or eval with untrusted input. Quoted ${items[@]} forwards separate elements; quoted ${items[*]} joins them. Array slices and negative subscripts are Bash features but require attention to sparse indexes and supported Bash version.

[GNU array reference](https://www.gnu.org/software/bash/manual/html_node/Arrays.html)

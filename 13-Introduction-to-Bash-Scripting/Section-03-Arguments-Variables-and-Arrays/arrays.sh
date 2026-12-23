#!/bin/bash
# Original local data fixture; no network or file mutation.
items=("daily backup" archive "")
printf 'dense count=%s\n' "${#items[@]}"
items[7]=audit
printf 'sparse count=%s\n' "${#items[@]}"
printf 'indices: %s\n' "${!items[*]}"
for i in "${!items[@]}"; do
    printf '%s=<%s>\n' "$i" "${items[i]}"
done
unset 'items[1]'
printf 'after removal=%s\n' "${#items[@]}"

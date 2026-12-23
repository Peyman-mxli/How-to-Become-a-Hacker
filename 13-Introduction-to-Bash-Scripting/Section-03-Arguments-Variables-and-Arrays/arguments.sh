#!/bin/bash
# Local input-only demonstration; no network or file mutation.
if [ "$#" -eq 0 ]; then
    printf 'Usage: %s LABEL [MORE ...]\n' "$0" >&2
    exit 1
fi
printf 'argc=%s\n' "$#"
i=1
for value in "$@"; do
    printf '%s=<%s>\n' "$i" "$value"
    ((i+=1))
done

#!/bin/bash
# Different original data from the private exercise; bounded single encoding.
text=abcdef
encoded=$(printf '%s' "$text" | base64) || exit 1
needle=Jj
if [[ "$encoded" == *"$needle"* && ${#encoded} -gt 5 ]]; then
    printf 'length=%s\nsuffix=%s\n' "${#encoded}" "${encoded: -4}"
else
    printf 'condition not met\n'
fi

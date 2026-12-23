#!/bin/bash
# Different original fixture; not the course exercise. GNU coreutils.
set -o pipefail
data=abc
for i in {1..3}; do
    data=$(printf '%s' "$data" | base64 -w 0) || exit 1
    printf 'iteration=%s length=%s\n' "$i" "${#data}"
done
printf 'Final=%s\n' "$data"

#!/bin/bash
PS4='+${BASH_SOURCE##*/}:${LINENO}: '
set -x
count=2
count=$((count + 3))
set +x
printf 'Total: %s\n' "$count"

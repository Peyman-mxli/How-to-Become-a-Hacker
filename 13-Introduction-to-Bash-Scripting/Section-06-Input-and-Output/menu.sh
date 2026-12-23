#!/bin/bash
# Offline fixture menu; never performs network actions.
summary() { printf 'Summary: local fixture\n'; }
details() { printf 'Details: synthetic records\n'; }
printf '1) Summary\n2) Details\n3) Both\nq) Exit\n' >&2
if ! IFS= read -r -p 'Select: ' opt; then
    printf 'Input unavailable\n' >&2; exit 2
fi
case "$opt" in
    1) summary ;;
    2) details ;;
    3) summary && details ;;
    q|Q) exit 0 ;;
    *) printf 'Invalid option\n' >&2; exit 2 ;;
esac

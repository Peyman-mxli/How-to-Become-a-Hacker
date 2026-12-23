#!/bin/bash
# Separate data from status and diagnostics.
count_args() {
    if (( $# == 0 )); then printf 'Missing arguments\n' >&2; return 1; fi
    printf '%s\n' "$#"
}
if result=$(count_args "$@"); then
    printf 'count=%s\n' "$result"
else
    rc=$?
    printf 'failed=%s\n' "$rc" >&2
    exit "$rc"
fi

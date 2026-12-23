#!/bin/bash
# Offline status fixture only: no ping, sockets, or network.
if (( $# == 0 )); then set -- 0 1 0 2; fi
if (( $# > 100000 )); then printf 'Too many fixture entries\n' >&2; exit 2; fi
success=0
failure=0
total=0
for rc in "$@"; do
    if [[ ! $rc =~ ^(0|[1-9][0-9]{0,2})$ ]] || (( rc > 255 )); then
        printf 'Invalid fixture status: %s\n' "$rc" >&2
        exit 2
    fi
    if (( rc == 0 )); then success=$((success+1))
    else failure=$((failure+1))
    fi
    total=$((total+1))
done
if (( total == 0 )); then printf 'No entries\n'; exit 0; fi
printf 'success=%s non-success=%s total=%s percent=%s\n' "$success" "$failure" "$total" "$((100*success/total))"

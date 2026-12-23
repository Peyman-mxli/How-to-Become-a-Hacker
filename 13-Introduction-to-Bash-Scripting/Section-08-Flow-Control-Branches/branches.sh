#!/bin/bash
# Original local fixture; does not touch any network or other files.
fail_summary=0
if [[ $# -eq 1 && $1 == --fail-summary ]]; then fail_summary=1
elif [[ $# -ne 0 ]]; then printf 'Invalid argument\n' >&2; exit 2
fi
summary() {
    if ((fail_summary)); then printf 'Summary failed\n' >&2; return 7; fi
    printf 'Local summary\n'
}
details() { printf 'Local details\n'; }
printf '1) Summary\n2) Details\n3) Both\nq) Exit\n' >&2
if ! IFS= read -r -p 'Select: ' opt; then printf 'Input unavailable\n' >&2; exit 2; fi
case "$opt" in
    1) summary ;;
    2) details ;;
    3) summary && details ;;
    q|Q) exit 0 ;;
    *) printf 'Invalid option\n' >&2; exit 2 ;;
esac

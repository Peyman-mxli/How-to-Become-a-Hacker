#!/bin/bash
# Local-only teaching fixture.
label=global
show_args() {
    printf 'count=%s\n' "$#"
    local arg
    for arg in "$@"; do printf '<%s>\n' "$arg"; done
}
inner() { printf 'inner=%s\n' "$label"; }
outer() { local label=local; inner; }
show_args "$@"
outer
printf 'after=%s\n' "$label"

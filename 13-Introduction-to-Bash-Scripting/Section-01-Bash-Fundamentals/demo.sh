#!/bin/bash
# Offline synthetic records only.
if [ "$#" -eq 0 ]; then
    printf 'Usage: %s <label>\n' "$0"
    exit 1
fi
label=$1
records=('alpha:up' 'beta:down' 'gamma:up')
show_records() {
    printf 'Fixture: %s\n' "$label"
    printf '%s\n' "${records[@]}"
}
count_records() {
    local up=0 total=0 record
    for record in "${records[@]}"; do
        if [[ $record == *:up ]]; then
            ((up += 1))
        fi
        ((total += 1))
    done
    printf '%s out of %s simulated records available.\n' "$up" "$total"
}
read -r -p '1) Show 2) Count 3) Both: ' opt
case "$opt" in
    1) show_records ;;
    2) count_records ;;
    3) show_records && count_records ;;
    *) exit 0 ;;
esac

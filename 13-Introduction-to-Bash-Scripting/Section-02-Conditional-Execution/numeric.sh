#!/bin/bash
if [ "$#" -ne 1 ]; then
    printf 'Usage: %s INTEGER\n' "$0" >&2
    exit 1
fi
value=$1
if ! [[ $value =~ ^-?(0|[1-9][0-9]{0,8})$ ]]; then
    printf '%s\n' 'Expected a bounded decimal integer.' >&2
    exit 1
fi
if [ "$value" -gt 10 ]; then
    printf '%s\n' 'Greater than 10'
elif [ "$value" -lt 10 ]; then
    printf '%s\n' 'Less than 10'
else
    printf '%s\n' 'Equal to 10'
fi

#!/bin/bash
value='training'
for counter in {1..4}; do
    value=$(printf '%s' "$value" | base64 -w 0)
    if [ "$counter" -eq 4 ]; then
        printf 'Characters: '
        printf '%s' "$value" | wc -m
    else
        printf 'Completed iteration %s\n' "$counter"
    fi
done

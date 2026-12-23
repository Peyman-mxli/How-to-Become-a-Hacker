#!/bin/bash
if (( $# != 1 )); then
    printf 'Usage: %s LABEL\n' "$0" >&2
    exit 1
fi
label=$1
printf 'Report: %s\n' "$label"

#!/bin/bash
# Local disposable data, no network.
tmp=$(mktemp -d) || exit 1
trap 'rm -rf -- "$tmp"' EXIT
printf 'data\n' > "$tmp/full" || exit 1
: > "$tmp/empty" || exit 1
ln -s missing "$tmp/dangling" || exit 1
label="daily backup"
[[ "$label" == *"backup"* ]] && printf 'literal match\n'
[[ 10 -gt 2 ]] && printf 'numeric greater\n'
[[ -f "$tmp/full" && -s "$tmp/full" ]] && printf 'nonempty regular\n'
[[ -f "$tmp/empty" && ! -s "$tmp/empty" ]] && printf 'empty regular\n'
[[ -d "$tmp" ]] && printf 'directory\n'
[[ -L "$tmp/dangling" && ! -e "$tmp/dangling" ]] && printf 'dangling link\n'

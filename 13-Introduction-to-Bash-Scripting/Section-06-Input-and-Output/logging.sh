#!/bin/bash
# Disposable fixture; no DNS/WHOIS/network operations.
set -o pipefail
tmp=$(mktemp -d) || exit 1
trap 'rm -rf -- "$tmp"' EXIT
printf 'first\n' | tee -- "$tmp/results.txt" || exit 1
printf 'second\n' | tee -a -- "$tmp/results.txt" || exit 1
data=$(printf 'private fixture\n' | tee -- "$tmp/captured.txt") || exit 1
printf 'Captured: <%s>\n' "$data"
printf '%s\n' 'demo.invalid has address 192.0.2.10' | grep 'has address' | cut -d ' ' -f4 | tee -- "$tmp/hosts.txt" || exit 1
printf '%s\n' 'NetRange: 192.0.2.0 - 192.0.2.255' 'CIDR: 192.0.2.0/24' | grep -E 'NetRange|CIDR' | tee -a -- "$tmp/ranges.txt" || exit 1
printf 'Combined files:\n'
cat -- "$tmp/results.txt" "$tmp/captured.txt" "$tmp/hosts.txt" "$tmp/ranges.txt" || exit 1
false | tee /dev/null
rc=$?
printf 'pipeline status=%s\n' "$rc"
(( rc == 1 ))

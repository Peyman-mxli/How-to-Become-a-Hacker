#!/usr/bin/env bash
# Read-only inventory; no installation or configuration changes.
set -u
printf 'Kernel: %s\n' "$(uname -s)"
for tool in python3 git docker code nvim lms wsh warp-terminal; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '%s: available\n' "$tool"
  else
    printf '%s: not found on PATH\n' "$tool"
  fi
done
printf '%s\n' 'PATH absence does not prove an application is not installed.'

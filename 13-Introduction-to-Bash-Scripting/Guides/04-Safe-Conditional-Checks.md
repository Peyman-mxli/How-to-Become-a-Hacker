# Field guide — Safe local preflight checks
For a personal deployment checklist, distinguish input shape, object type and actual I/O result. Example uses a nonsecret local fixture:
```bash
if [[ $# -ne 1 || -z ${1-} ]]; then
    printf 'Usage: %s PATH\n' "$0" >&2; exit 2
fi
path=$1
if [[ ! -f "$path" || ! -r "$path" || ! -s "$path" ]]; then
    printf 'Require a nonempty readable regular file\n' >&2; exit 1
fi
printf 'Preflight passed (not proof of successful later I/O)\n'
```
-ne compares count, -z empty string, -f regular file, -r readable, -s nonempty, ! negation, || any failure triggers rejection. Actual opening may still fail due to ACLs, path races, filesystem policy, or parent traversal; handle read status separately. This does not validate format or application authorization. Never print secret file contents, chmod production files just to bypass access checks, or use a potentially malicious path in privileged shell scripts. Consider symlink policy and trusted parent directories. Test with harmless fixtures, not production UniTrack configuration. For numeric thresholds validate a bounded decimal string before arithmetic. Use `bash -n` for syntax, unit cases for behavior, and explicit error paths. [GNU conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html).

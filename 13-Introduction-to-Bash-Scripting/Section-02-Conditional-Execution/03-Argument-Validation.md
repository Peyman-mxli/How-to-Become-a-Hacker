# Argument validation
$# counts positional arguments; $0 invocation name; $1 first; "$@" preserves each argument. An empty string is still an argument. Example:
```bash
if [ "$#" -eq 0 ]; then
    printf 'Usage: %s LABEL\n' "$0" >&2
    exit 1
elif [ "$#" -eq 1 ]; then
    label=$1
else
    printf '%s\n' 'Too many arguments' >&2
    exit 1
fi
printf '%s\n' "$label"
```
printf format fixed, %s string, >&2 writes stderr. exit 1 signals failure; assignment doesn't need splitting. Test zero, one, two and empty quoted argument. Argument count does not validate domain syntax or authorization. Use separate checks as appropriate. Do not use eval on arguments.
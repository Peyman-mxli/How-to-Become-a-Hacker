# Field guide — Safe argument handling
For a local administrative script, begin with exact cardinality and content checks. Example:
```bash
if [ "$#" -ne 1 ] || [ -z "${1-}" ]; then
    printf 'Usage: %s NONEMPTY_LABEL\n' "$0" >&2
    exit 2
fi
label=$1
printf 'Selected: <%s>\n' "$label"
```
-ne means not equal, || runs right-hand test if left fails, -z tests zero length, and ${1-} avoids an unset-parameter error even with nounset enabled. Missing, excess and empty input fail; one nonempty label succeeds. Validation above is only presence validation: syntax, scope, allowed identifiers and length must be separately checked when relevant.
Use `command -- "$value"` where supported to stop option interpretation, and arrays to store command arguments rather than composing shell source. Never use eval for data. Quoting is not equivalent to permission checks or allowlisting. A filename beginning with - is still an option unless the consuming command stops option parsing or receives a safe path. For filenames, distinguish existence, permissions and symbolic links. Do not treat logs or user-supplied strings as shell commands. For UniTrack local automation, pass a non-secret deployment label, not production credentials. Review child-process environment and history before handling sensitive data.
Troubleshoot count by printing one value per iteration using quoted $@. Capture status before logging. Use bash -n for syntax and local fixtures for behavioral testing. GNU Bash official [quoting](https://www.gnu.org/software/bash/manual/html_node/Quoting.html) and [special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html).

# 03 — Arguments, Variables, and Arrays

[Module index](README.md) | [Full classroom](Section-03-Arguments-Variables-and-Arrays/README.md) | [Command reference](Tools/03-Arguments-Commands.md) | [Offline simulator](Assets/03-Arguments.html)

## Learning objectives and prerequisites
Use Bash in Ubuntu WSL2, Linux, or the Academy Pwnbox. No target or internet connection is required. Check the interpreter with `bash --version`. By the end, distinguish command-line input from stored data, validate argument count, use positional and special parameters, safely expand scalar and array values, and explain quoting and exit status. Familiarity with Section 02 conditionals is sufficient.

![Eight original diagrams: argument mapping, count, exit status, assignment, quoting, IFS, array indexing and sparse arrays](Assets/03-Arguments.svg)

## 1. Positional parameters
When running `bash inventory.sh example.test 443`, Bash sets `$0` to inventory.sh, `$1` to example.test and `$2` to 443. Parameters are assigned by invocation, not by IFS. The invoking shell parses quoted words before the script receives them. The lesson's nine-argument limit is a simplification: use `${10}` and higher indices. `$10` means first argument followed by literal 0, not argument ten. Parameters are not ordinary assignable names; use set -- and shift to replace or advance them.

## 2. Argument guard and execution
```bash
#!/bin/bash
if [ "$#" -eq 0 ]; then
    printf 'Usage: %s LABEL\n' "$0" >&2
    exit 1
else
    label=$1
fi
printf 'Label: %s\n' "$label"
```
The shebang selects Bash for direct execution. [ is the test command, -eq compares integers, ] closes the test, then starts the success branch, printf uses a fixed format and %s inserts one string, >&2 sends usage to standard error, exit 1 sets a nonzero status, else handles a supplied argument, and fi closes the block. Assignments have no spaces around =; no dollar is used on the left. This guard accepts extra args and a quoted empty string; strengthen it when exactly one nonempty argument is required (see classroom).
Run `chmod +x inventory.sh` to add execute permission; `./inventory.sh` uses the shebang. `bash inventory.sh` selects Bash explicitly and needs read access, not the script execute bit. No sudo is required for a file you own. Direct execution can fail on a noexec mount or CRLF shebang. Without args, the script prints usage and returns 1; with example.test, it prints Label: example.test and normally returns 0.

## 3. Special parameters
| Parameter | Meaning |
|---|---|
| $# | Count of positional args (excludes $0) |
| $0 | Invocation name, not necessarily absolute path |
| $1, ${10} | Individual arguments |
| "$@" | Each argument retains its own boundary including empty strings |
| "$*" | Joined into one string using first IFS character |
| $$ | Invoking shell PID; can remain unchanged in a subshell |
| $? | Status of latest foreground pipeline; capture immediately |
| $! | Most recent background job PID |
| $- | Current shell option flags |

Zero means success by convention; nonzero meanings depend on command (grep 1 can mean no match, 2 error). Pipeline status usually reflects last command unless pipefail enabled. IFS controls splitting of unquoted expansions and read behavior; it does not re-parse already assigned positional parameters. Default separators are space, tab, newline.

## 4. Scalar assignment and expansion
`role="Security Student"` preserves the space; `role = "Security Student"` attempts to execute a command called role. `echo "$role"` expands as one argument; use `printf '%s\n' "$role"` for predictable output even with leading hyphens. Braces disambiguate `${role}_notes` from variable role_notes. Scalar Bash parameters generally store text; integer attributes, arithmetic contexts, arrays and readonly/export attributes exist. Use `declare -i count=2` and `((count+=3))` for integer arithmetic with trusted numeric data. Do not feed arbitrary user text into arithmetic or eval. Single quotes suppress expansion; double quotes allow parameter, command and arithmetic expansions while preserving field boundaries. In ordinary assignment RHS, word splitting and pathname expansion do not occur.

## 5. Indexed arrays
```bash
services=(web db "backup archive")
printf '%s\n' "${services[0]}"
printf 'Count: %s\n' "${#services[@]}"
printf '<%s>\n' "${services[@]}"
```
Expected output:
```text
web
Count: 3
<web>
<db>
<backup archive>
```
The parentheses construct an indexed array; [0] selects first element, braces delimit the expansion, # with @ counts assigned elements, and quoted @ expands each element separately. Quoting several words puts them in one element. Arrays can be sparse: `services[8]=monitor` sets index 8, not eight additional entries. Enumerate assigned indexes with `"${!services[@]}"`; append with `services+=("audit")`; remove with `unset 'services[0]'`. Associative arrays use string keys and require Bash 4+; explicit declare -A. They are not POSIX sh syntax. See the classroom for sparse indexing, defaults and array safety.

## 6. Defensive applications
Log labels, filenames and configuration inputs can contain spaces, wildcard characters and leading hyphens. Keep them as data with quoted expansion and fixed printf formats. For external commands that support it, use -- before untrusted operands, validate values, and do not build command strings for eval. Use local fixtures for learning and only authorized infrastructure for real assessment. UniTrack can use a local deployment checklist array without collecting passwords or passing secrets on the command line. No network scanning is part of this lesson.
 
## 7. Original practice
See [the lab](Section-03-Arguments-Variables-and-Arrays/05-Lab.md) for standalone WSL exercises, scripts, expected output and cleanup. All examples use fictional data or local filenames. No installation needed when Bash is present.

## References
- [GNU positional parameters](https://www.gnu.org/software/bash/manual/html_node/Positional-Parameters.html)
- [GNU special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU arrays](https://www.gnu.org/software/bash/manual/html_node/Arrays.html)
- [GNU quoting](https://www.gnu.org/software/bash/manual/html_node/Quoting.html)
- [GNU word splitting](https://www.gnu.org/software/bash/manual/html_node/Word-Splitting.html)
- [GNU parameter expansion](https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html)

## Questions and Answers
One supplied assessment (+30 available XP) asks for the echo expression selecting the second element of an array whose first element contains a quoted multiword string. The exact private response was supplied in chat; this public resource uses a distinct original exercise instead. Platform acceptance and earned XP not verified. No required Pwnbox or live practical.
Original review: given `labels=("daily backup" archive)`, which index selects archive? Index 1, because daily backup is a single element. Verify with `printf '%s\n' "${labels[1]}"`.

# Chapter 5 — Optional offline classroom and self-check
Prerequisites: Linux/WSL with Bash, existing checkout or downloaded scripts, no sudo, Pwnbox or network target. In the classroom directory:

1. `bash --version`: confirm Bash; for associative arrays use 4+. 
2. `bash -n arguments.sh arrays.sh` only parses the first script (remaining words are arguments); instead run `bash -n arguments.sh && bash -n arrays.sh` to validate both files. Zero means each parsed.
3. `bash arguments.sh "blue team" "" '*'`: expected argc=3 and indexed lines 1=<blue team>, 2=<>, 3=<*>. The last value is literal, not expanded.
4. `bash arguments.sh`: usage is printed and exit status 1. Immediately run `echo $?` to inspect.
5. `bash arrays.sh`: expected first dense array count=3; sparse count=4, index list 0 1 2 7, four distinct lines, then count=3 after removing index 1. Check each value and distinguish sparse indexing from length.
6. Try `bash -c 'set -- a b c d e f g h i j; printf "%s\n" "${10}"'`: j proves ten arguments are supported. The outer single quote prevents the parent shell expanding positional parameters.
7. Try `bash -c 'v="blue team"; printf "<%s>\n" "$v"; printf "<%s>\n" $v'`: one line with both words, then two lines. No file writes.
8. Optional on a personal copy: add chmod u+x, run ./arguments.sh alpha, restore previous mode with chmod u-x only if the execute bit was initially off. Do not change a shared checkout unnecessarily.
No persistent changes from steps 1–7; no cleanup needed.

## Review questions (original)
- Why does $# not count $0? It represents input parameters, not invocation name.
- What differs between a missing and an empty argument? A quoted empty string consumes a position.
- How to read argument 12? ${12}; $12 expands first argument plus 2.
- Why prefer printf '%s\n' "$value"? Fixed format, literal content and preserved boundary.
- Why iterate over array indexes directly? Sparse arrays may have gaps.
- How to preserve input for a child script? Use quoted $@; quoted $* merges values.
- Is exit status always 0 or 1? No; semantics depend on the command.
- What is an associative array? A string-keyed collection supported by Bash 4+.
All optional; no private assessment solution included.

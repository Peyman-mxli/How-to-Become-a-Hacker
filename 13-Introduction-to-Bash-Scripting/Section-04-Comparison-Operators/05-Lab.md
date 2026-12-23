# Chapter 5 — Optional local comparison lab and review
Prerequisites: existing Linux/WSL Bash, GNU coreutils, local checkout. No sudo or target. Work in this chapter directory.
1. `bash -n predicates.sh && bash -n encoding.sh`: both should parse.
2. `bash predicates.sh`: creates a private temporary directory with empty/nonempty files and links, checks predicates, and removes its own temporary objects on exit. Expected lines: literal match, numeric greater, nonempty regular, empty regular, directory, dangling link. No permissions altered outside fixture.
3. `bash encoding.sh`: original input, single bounded encoding, literal substring and length condition, then suffix; expected length=8 and suffix=Y2RlZg== (for the six-byte abcdef fixture the correct complete encoding is YWJjZGVm; the script prints the last four characters). See actual expected result below: length=8, suffix=ZGVm. This exercise uses distinct data and does not replicate the assessment.
4. `bash -c 's="blue team"; [[ $s == *team* ]] && printf "match\n"'`: match. Change team to red; no output. 
5. `LC_ALL=C bash -c '[[ 10 < 2 ]]; printf "lexical=%s\n" "$?"; [[ 10 -lt 2 ]]; printf "numeric=%s\n" "$?"'`: lexical=0, numeric=1. 
6. `bash -c 's=abcdef; printf "%s %s\n" "${#s}" "${s: -3}"'`: 6 def. The space before -3 denotes negative offset, not default syntax.
7. `bash -c 'false && printf "unreachable\n"; true || printf "unreachable\n"; printf "done\n"'`: only done.
8. `man ascii`: if installed, inspect A/a and NUL; q exits. No package installation required.
The predicate fixture uses mktemp -d and cleanup trap scoped to its generated directory. No cleanup needed for other exercises.

## Original review and answers
- Which flags check regular and nonempty? -f and -s; combine with &&.
- Is a dangling link non-existent in every sense? No, -L can succeed while -e fails.
- Why does [[ 10 < 2 ]] differ from [[ 10 -lt 2 ]]? Lexical vs arithmetic.
- How to negate readability? [[ ! -r "$path" ]].
- What does a true Bash test return? 0.
- Why quote a search variable but leave surrounding stars unquoted? Match its literal contents anywhere.
- What is the difference between ${#text} and wc -c? Character count vs byte count; pipeline input and newline may also differ.
- Why avoid changing encoding flags in a reproducibility exercise? They alter bytes and line wrapping.
All practice is optional, not evidence of HTB completion.

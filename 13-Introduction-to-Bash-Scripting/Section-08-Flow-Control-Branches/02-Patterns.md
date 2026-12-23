# Chapter 2 — Patterns, quoting and order
Case patterns follow glob-style rules: * zero/more characters, ? one, [abc] character set, [!abc] negated set, ranges locale-dependent. | separates alternatives. Quoted characters are literal. Use unquoted * for fallback; quoted "*" only matches star. Keep wildcard last.
```bash
name=report.txt
case "$name" in
    report.txt) printf 'Exact\n' ;;
    *.txt) printf 'Text extension\n' ;;
    *) printf 'Other\n' ;;
esac
```
Expected Exact; putting *.txt earlier would shadow report.txt. `*.txt` only checks the name, not MIME type or safety. To compare data against a literal variable even containing * use `case "$word" in "$expected") ... ;; esac`. For numeric class, [0-9] matches one digit, not arbitrary length; [0-9]* means digit followed by anything, so use a bounded regex with [[ ]] for numeric validation. Case default case-sensitive; shopt -s nocasematch changes matching for Bash conditionals; scope in a subshell to avoid surprising other code. Use C locale for ASCII ranges where appropriate.
[GNU pattern matching](https://www.gnu.org/software/bash/manual/html_node/Pattern-Matching.html)

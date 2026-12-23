# Chapter 4 — Length and output boundaries
Scalar `${#value}` counts characters according to the current Bash locale. In a UTF-8 locale, é is one character but two bytes (UTF-8 encoded U+00E9). Combining marks can increase code-point counts without adding visible glyphs; this is not a grapheme counter. Bash cannot store embedded NUL.
```bash
label="blue team"
printf 'stored=%s\n' "${#label}"
printf '%s' "$label" | wc -m
printf '%s\n' "$label" | wc -m
printf '%s' "$label" | wc -c
```
Expected 9,9,10,9 for ASCII. Fixed printf format determines whether newline is present; wc reads the stream, while Bash expansion measures the stored string. Command substitution strips trailing newline; embedded newline counts remain. Array expansion ${#items[@]} counts elements; ${#items[0]} measures first element. This is relevant to exact grading and log parsing. For UTF-8 practice check locale with `locale charmap`; results differ in C locale. Do not claim bytes equal characters for arbitrary strings.
[GNU parameter expansion](https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html) · [GNU wc](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html)

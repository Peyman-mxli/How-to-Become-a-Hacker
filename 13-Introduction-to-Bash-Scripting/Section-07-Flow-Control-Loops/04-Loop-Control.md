# Chapter 4 — Break, continue, nested loops
break exits current loop; continue skips remaining body and resumes next iteration. In a C-style for, update expression runs after continue. In while/until there is no separate update; ensure progress before continue.
```bash
for n in 1 2 3 4 5; do
    if ((n==2)); then continue; fi
    if ((n==4)); then break; fi
    printf '%s\n' "$n"
done
```
Expected 1 and 3. Source prints counter before testing, so 2 and 4 appear there. Optional depth argument break 2 exits two enclosing loops; continue 2 resumes next iteration of outer loop. Prefer simple control structure or functions returning status over convoluted deep nesting.
```bash
for a in one two; do
    for b in alpha beta; do
        printf '%s/%s\n' "$a" "$b"
    done
done
```
Expected four lines. Work grows multiplicatively: 2×2=4. Check cardinality, bounds, resource budget and authorization before any real infrastructure work. Avoid unbounded address expansion and network loops. Test empty list, one value, skip and early stop with original fixtures.
[GNU builtins](https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html)

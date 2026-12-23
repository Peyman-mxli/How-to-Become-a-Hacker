# Chapter 1 — For iteration
for expands a list once, then assigns each element to a variable. Use a quoted array expansion for literal boundaries:
```bash
items=("blue team" archive "")
for item in "${items[@]}"; do printf '<%s>\n' "$item"; done
```
Expected <blue team>, <archive>, <>. Unquoted expansion can split or glob values. An empty array produces no iterations, unlike a quoted empty element. for without in uses positional args. Brace expansion {1..4} is static; for dynamic bounds use arithmetic form:
```bash
limit=3
for ((i=1; i<=limit; i++)); do printf '%s\n' "$i"; done
```
Expected 1,2,3. Initial expression sets i; condition checked before body; update runs after body and continue. All expressions are arithmetic, so validate external limit first; Bash fixed-width numeric overflow and untrusted arithmetic expressions matter. Count planned work before nesting loops. Source uses ping and WHOIS on address lists; do not treat DNS/allocation results as permission to contact additional systems. Our examples only print fixture labels.
[GNU looping constructs](https://www.gnu.org/software/bash/manual/html_node/Looping-Constructs.html)

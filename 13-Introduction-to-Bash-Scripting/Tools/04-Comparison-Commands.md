# Command reference
| Syntax | Meaning |
|---|---|
| [ "$a" = "$b" ] / != | Literal equality / inequality |
| [[ "$a" == "$b" ]] | Literal equality when RHS quoted |
| [[ "$a" == *"$b"* ]] | Literal substring with glob stars |
| [[ $a =~ regex ]] | Extended regex |
| [[ $a < $b ]] / > | Lexical, current locale |
| -z / -n | Zero / nonzero length |
| -eq / -ne | Integer equality / inequality |
| -lt / -le | Less / less or equal |
| -gt / -ge | Greater / greater or equal |
| (( n > 5 )) | Arithmetic predicate |
| -e / -f / -d | Exists / regular file / directory |
| -L / -h | Symlink |
| -N | mtime later than atime |
| -O / -G | Effective owner / effective group match |
| -s | Nonzero size |
| -r / -w / -x | Readable / writable / executable or searchable |
| ! / && / OR (two pipes) | Negate / conjunction / disjunction |
| $? / exit N | Previous status / terminate with N |
| man ascii | Local ASCII manual, q exits |
| LC_ALL=C | Locale override |
| base64 / base64 -d | Encode / decode |
| base64 -w 0 | GNU no wrapping |
| ${#var} / ${var: -4} | Length / suffix |
| printf '%s\n' "$var" | Literal formatted output |
| wc -m / wc -c | Characters / bytes |
| bash -n script.sh | Syntax check only |

Use `[[ ]]` and `(( ))` in Bash, not generic sh. See [GNU Bash manual](https://www.gnu.org/software/bash/manual/).

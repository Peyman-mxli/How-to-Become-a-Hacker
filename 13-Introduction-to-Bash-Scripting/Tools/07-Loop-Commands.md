# Command reference — Flow control
| Syntax | Meaning |
|---|---|
| for x in a b c; do ...; done | One iteration per expanded word |
| for x in "${arr[@]}"; do ...; done | Preserve array element boundaries |
| for x; do ...; done | Iterate positional args |
| {1..10} | Static brace expansion |
| for ((i=0; i<n; i++)); do ...; done | Arithmetic for loop |
| while test; do ...; done | Repeat while test status zero |
| until test; do ...; done | Repeat until test status zero |
| IFS= read -r line | Read a line, preserve whitespace/backslash |
| break / break N | Exit one/N enclosing loops |
| continue / continue N | Skip rest of current/Nth loop iteration |
| ((n++)) / n=$((n+1)) | Update counter (different status semantics) |
| ${#var} / wc -c | Stored character length / input bytes |
| base64 / base64 -d | Encode/decode |
| base64 -w 0 | GNU disable line wrapping |
| sed 's/x/y/g' | Replace all matches per line |
| openssl enc -aes-128-cbc -a -d | Source legacy fixture decrypt options |
| bash -n file.sh | Parse without execution |
| ping -c 1 HOST | Source only: one ICMP probe; not executed |
| whois / prips | Source only: allocation query/range expansion, not run |
See [GNU Bash manual](https://www.gnu.org/software/bash/manual/).

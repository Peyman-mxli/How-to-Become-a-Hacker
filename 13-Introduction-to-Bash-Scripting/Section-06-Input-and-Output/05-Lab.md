# Chapter 5 — Optional local lab
Prerequisites: Bash, GNU tee/cat/grep/cut/awk and mktemp available. No sudo, network or new installs. Work in chapter directory.
1. `bash -n menu.sh && bash -n logging.sh` — syntax checks.
2. `printf '1\n' | bash menu.sh` — menu on stderr, then Summary: local fixture. Prompt from read -p not displayed on nonterminal stdin.
3. `printf '3\n' | bash menu.sh` — Summary plus Details lines in order.
4. `printf 'q\n' | bash menu.sh` — menu then successful exit. `printf 'bad\n' | bash menu.sh` and `bash menu.sh </dev/null` — diagnostic on stderr, status 2.
5. `bash logging.sh` — first and second visible from direct tee, Captured: <private fixture>, synthetic documented IP and range fields, combined display and pipeline status=1. It writes only under its own generated temp directory and cleans on exit.
6. `bash -c 'false | true; printf "%s\n" "$?"'` — 0. `bash -c 'set -o pipefail; false | true; printf "%s\n" "$?"'` — 1.
7. `printf '%s\n' '  path\name  ' | (IFS= read -r line; printf '<%s>\n' "$line")` — whitespace/backslash preserved.
8. `bash -c 'v=$(printf "a\n\n"); printf "<%s>\n" "$v"'` — <a> (trailing newlines stripped).
No persistent temp artifacts expected from the scripts; no cleanup of other paths. Never try live DNS/WHOIS or large ranges merely to complete this section.

## Review
- What is stdin's FD? 0. stdout 1, stderr 2.
- Why use read -r? Preserve backslashes.
- Is quoted "*" default pattern? No; unquoted * matches all.
- How does tee -a differ? It appends instead of overwriting.
- Does tee inside $(...) show live output? No, its stdout is captured.
- Does pipe transmit stderr automatically? No.
- Why enable pipefail? Surface upstream failures in pipeline status.
- Why use cat with multiple files? Concatenate in order, without implicit headings.
- Does menu consent establish authorization? No, explicit scope must exist.
No mandatory platform question in this section.

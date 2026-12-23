# 07 — Flow Control: Loops

[Module index](README.md) | [Expanded classroom](Section-07-Flow-Control-Loops/README.md) | [Command reference](Tools/07-Loop-Commands.md) | [Offline simulator](Assets/07-Loops.html)

## Prerequisites and objectives
Existing Bash and GNU coreutils in Linux/WSL2. No privileged action, installation or live network target. Understand branches (if/elif/else and case) versus repeated execution (for, while, until), list expansion, loop bounds, nested iteration, break/continue, and reproducible repeated transformations. Source CIDR activity is static analysis; original practice is offline.

![Eight original loop learning panels](Assets/07-Loops.svg)

## 1. For loops
```bash
for item in 1 2 3 4; do
    printf '%s\n' "$item"
done
```
Expected 1–4, one per line. for begins a loop, item is assigned one expanded word per iteration, in introduces list, do starts body, done ends body. Semicolon or newline separates syntax. With `files=("daily report" archive "")`, use `for file in "${files[@]}"` to preserve boundaries and empty elements. Unquoted scalar list expansion splits and globs; the source ipaddr is a whitespace-separated scalar, not necessarily an array. `for i in {1..4}` uses Bash brace expansion before execution; variable endpoints do not work as dynamic brace bounds. Use `for ((i=1; i<=limit; i++))` with a validated numeric limit. With no in clause, for iterates positional args as if quoted $@. An empty list runs zero times. For loop status is last executed body command or zero if none.

Source example uses a list of addresses and ping -c 1 to send one request per authorized host. Historical statistics show replies, timing, TTL and packet loss, not comprehensive host inventory. No response does not prove an offline host. The source network_range function loops over ipaddr, requests WHOIS, filters NetRange/CIDR using grep and appends via tee; a second request plus awk extracts CIDR and prips expands addresses. Capture masks live stdout, allocations vary in format and do not confer permission, ranges may be huge, and variables can be overwritten across iterations. No such request or expansion is performed here. Use approved scope and local fixtures.

## 2. While loops
```bash
counter=0
while [ "$counter" -lt 5 ]; do
    counter=$((counter+1))
    printf 'Counter: %s\n' "$counter"
done
```
while executes body when condition command status is 0, checking before each iteration. -lt is integer less-than. Increment before next condition ensures progress. Expected 1–5. A counter is not mandatory: a stream read loop can terminate at EOF. Infinite loops may be intentional but require a safe stop mechanism; avoid accidental busy waits.
```bash
while IFS= read -r line; do
    printf '<%s>\n' "$line"
done < fixture.txt
```
Preserve whitespace and backslashes; an unterminated final line may need explicit handling. Source inner while resets stat=1 for every host and decrements it in both ping branches, so body runs exactly once per host, not a retry. Prefer one direct status check for this logic. Initialize counters before iterating and do not label all failures as unreachable.

## 3. Break and continue
break exits the innermost loop by default; continue skips the rest of current iteration and proceeds to next test/update. Both optionally accept a depth N to act on enclosing loops; avoid unnecessary multi-level flow.
```bash
counter=0
while ((counter<8)); do
    counter=$((counter+1))
    printf 'Counter: %s\n' "$counter"
    if ((counter==2)); then
        continue
    elif ((counter==4)); then
        break
    fi
    printf 'Work: %s\n' "$counter"
done
```
Expected Counter 1, Work 1, Counter 2, Counter 3, Work 3, Counter 4 (with colon as in script). In the source, output occurs before continue, therefore Counter: 2 is printed. Update before continue to prevent a stuck while counter. Numeric equality uses -eq or ((...)), rather than lexical == when testing integers. Arithmetic command zero-result status can trigger errexit; assignment increments avoid that common trap.

## 4. Until loops
```bash
counter=0
until [ "$counter" -eq 10 ]; do
    counter=$((counter+1))
    printf 'Counter: %s\n' "$counter"
done
```
until runs while test returns nonzero and stops when test returns zero (true), not when false. Expected 1–10. Both while and until may execute zero times if initial condition precludes entry. Test exact equality only where step reliably reaches target; use threshold plus bounded steps where overshoot is possible. Use small, explicit limits and do not treat all nonzero command results as transient retry signals.

## 5. Nested loops
```bash
for group in daily weekly; do
    for item in summary details; do
        printf '%s/%s\n' "$group" "$item"
    done
done
```
Expected daily/summary, daily/details, weekly/summary, weekly/details. Two outer times two inner means four actions. Use descriptive names and keep depth small; complexity can multiply resource use. Do not create unbounded network enumeration based on discovery data. Review planned count and approved targets first. Use fixed synthetic data for practice.

## 6. Repeated transformation exercise
Source uses a fixed for loop with repeated Base64 encoding of a training variable, then assigns a length-derived value to a variable named salt and invokes a supplied decrypt function if nonempty. Base64 is reversible encoding, not a cryptographic hash or encryption. Source echo adds newline, unquoted expansion joins split words with spaces, GNU base64 wraps at 76 columns by default, command substitution strips trailing newlines. For reproducibility preserve exact source behavior; wc -c on echo output includes the final newline and may differ from character count. For general code prefer fixed printf formats, quoted values and explicit wrapping. Repeated encoding grows data; use bounded loops and caps.
The provided function uses successive sed substitutions (s/old/new/g means replace all matches per line), then Base64 decode and OpenSSL enc -aes-128-cbc -a -d -salt -pass pass:value. -a processes Base64, -d decrypts, -salt selects salted format, -pass passes a password source; the variable named salt is actually used as a passphrase, not supplied as cryptographic salt. The historical format uses legacy password-based key derivation; OpenSSL may emit a warning even with successful plaintext. Do not change KDF options when decrypting an existing fixture; for new real encryption use reviewed authenticated encryption and modern secret handling, not a predictable length-derived password, CBC alone or command-line secrets. Source data is an intentionally supplied training fixture, not a live service or unknown credential. Exact solution and flag not published here. Original offline lab uses a different bounded encoding fixture, no OpenSSL dependency for public scripts.

## References
- [GNU Bash looping constructs](https://www.gnu.org/software/bash/manual/html_node/Looping-Constructs.html)
- [Bourne Shell builtins: break and continue](https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html)
- [GNU base64](https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html)
- [GNU sed substitution](https://www.gnu.org/software/sed/manual/html_node/The-_0022s_0022-Command.html)
- [OpenSSL enc documentation](https://docs.openssl.org/3.0/man1/openssl-enc/)
- [HTB forum discussion on the output convention](https://forum.hackthebox.com/t/flow-control-loops-introduction-to-bash-scripting/264420)

## Questions and Answers
One mandatory question (+30 available XP) uses repeated encoding to derive a value for the supplied decrypt function. Reproduced in isolated Bash/GNU base64/OpenSSL with exit status 0; independent matching public walkthrough and official HTB forum discussion corroborate final-output convention. Exact intermediate and final answers supplied privately, not published. Platform acceptance and earned XP unverified. No required Pwnbox or network.
Original review: how many executions for a loop over three array entries, including an empty string? Three when quoted array expansion is used; see the classroom.

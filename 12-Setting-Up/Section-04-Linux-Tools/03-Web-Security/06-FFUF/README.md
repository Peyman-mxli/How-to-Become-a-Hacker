# FFUF (Fuzz Faster U Fool) — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What and why
A Go-based HTTP fuzzer that substitutes inputs into request templates. Results are HTTP observations, not automatic findings.

## Internal operation
It reads a wordlist and replaces a marked input; responses can be compared by status, size, words and time. False positives occur with redirects and wildcard responses.

## Install individually
On a compatible Debian-family training environment only, check actual candidate and review simulation:
```bash
apt-cache policy ffuf
apt-get -s install ffuf
sudo apt install ffuf
ffuf -V
```
policy reads metadata; -s simulates; sudo authorizes package changes; the final command checks availability. Stop if no candidate or unexpected changes; never mix distro repositories. Installation is optional and unexecuted.

## Guided practical example
Create an empty training folder, add a file named hello.txt containing hello, and start python3 -m http.server 8765 --bind 127.0.0.1 there. In a separate terminal, create a two-entry list in a new scratch folder.
```bash
printf '%s\n' hello.txt absent.txt > demo-inputs.txt
ffuf -w demo-inputs.txt -u http://127.0.0.1:8765/FUZZ -mc 200 -t 1
```
-w selects the two synthetic inputs, -u specifies the local template, FUZZ is the substitution marker, -mc matches 200, -t 1 limits concurrency. Expected hello.txt match, absent.txt not matched. Stop local server after lab. No external hosts, credentials or hidden paths.

## Troubleshooting
If both paths return 200, inspect server behavior; status alone does not prove content. If missing, check actual paths and port. Use only your own fixtures.

## Review
What input does the tool consume? What does the output prove and not prove? How would you verify the result manually on your own fixture? Record actual version and output only after execution. All results above are expected, not observed.

## References
- [Project documentation](https://github.com/ffuf/ffuf)
- [Kali tool index](https://www.kali.org/tools/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

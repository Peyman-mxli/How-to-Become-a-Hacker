# Gobuster — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What and why
A Go-based discovery utility with several modes. Directory mode compares web responses to candidate paths; DNS and vhost modes are distinct.

## Internal operation
It builds requests from candidate words and records responses according to filtering rules. Redirects and catch-all routes can cause misleading results.

## Install individually
On a compatible Debian-family training environment only, check actual candidate and review simulation:
```bash
apt-cache policy gobuster
apt-get -s install gobuster
sudo apt install gobuster
gobuster --help
```
policy reads metadata; -s simulates; sudo authorizes package changes; the final command checks availability. Stop if no candidate or unexpected changes; never mix distro repositories. Installation is optional and unexecuted.

## Guided practical example
Create a new empty training directory containing hello.txt, start python3 -m http.server 8765 --bind 127.0.0.1 there. In separate scratch directory create a two-item list.
```bash
printf '%s\n' hello.txt absent.txt > demo-inputs.txt
gobuster dir -u http://127.0.0.1:8765 -w demo-inputs.txt -t 1
```
dir selects directory mode; -u local base URL; -w file; -t 1 one worker. Expect known hello.txt to return 200 and absent.txt 404 (default filtering may hide 404). Stop server. Only synthetic already-known filenames.

## Troubleshooting
Wildcard/catch-all response or changed options: consult installed help and inspect manual response. Do not expand list or scope on real services.

## Review
What input does the tool consume? What does the output prove and not prove? How would you verify the result manually on your own fixture? Record actual version and output only after execution. All results above are expected, not observed.

## References
- [Project documentation](https://github.com/OJ/gobuster)
- [Kali tool index](https://www.kali.org/tools/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

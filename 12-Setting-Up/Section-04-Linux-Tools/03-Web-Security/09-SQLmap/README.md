# SQLmap — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## What and why
Automates SQL injection detection and assessment under authorization. SQL injection occurs when input is interpreted as SQL syntax rather than data.

## Internal operation
It compares application responses to selected test requests. Different DB engines and app behavior affect results. Automation can change data or impact services, so this setup chapter uses offline review and a safe coding comparison.

## Install individually
On a compatible Debian-family training environment only, check actual candidate and review simulation:
```bash
apt-cache policy sqlmap
apt-get -s install sqlmap
sudo apt install sqlmap
sqlmap --version
```
policy reads metadata; -s simulates; sudo authorizes package changes; the final command checks availability. Stop if no candidate or unexpected changes; never mix distro repositories. Installation is optional and unexecuted.

## Guided practical example
No target or vulnerable service needed. Run version/help locally and use Python standard sqlite3 to understand the defensive concept.
```bash
sqlmap --version
sqlmap -h
python3 -c 'import sqlite3; c=sqlite3.connect(":memory:"); print(c.execute("SELECT ?", ("training input",)).fetchone())'
```
--version identifies build; -h prints options without sending requests. Python parameter binding keeps input as data; ? is placeholder and tuple supplies value. Expected ('training input',). No database dump, authentication bypass or live probe. In later authorized labs verify scope and data impact before any active test.

## Troubleshooting
Do not assume a package is current or a tool finding is proof. If Python sqlite3 absent use supported Python. Avoid automated testing of production data.

## Review
What input does the tool consume? What does the output prove and not prove? How would you verify the result manually on your own fixture? Record actual version and output only after execution. All results above are expected, not observed.

## References
- [Project documentation](https://sqlmap.org/)
- [Kali tool index](https://www.kali.org/tools/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

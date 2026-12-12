# Python 3 — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A general-purpose interpreted language for automation, data handling and applications. A virtual environment separates project dependency paths from the system interpreter.

## Internal operation
The interpreter runs Python statements; standard library provides modules. venv creates a dedicated interpreter environment, not an OS security sandbox.

## Individual installation or legacy policy
Check the actual available package(s), simulate before changes, and install only if needed on supported Debian-family training system:
```bash
apt-cache policy python3 python3-venv
apt-get -s install python3 python3-venv
sudo apt install python3 python3-venv
python3 --version
```
If candidate is absent, stop; use official supported alternative. policy reads metadata, -s simulates, sudo authorizes package changes. No installation executed.

## Practical example
```bash
root=$(mktemp -d)
python3 -m venv "$root/.venv"
"$root/.venv/bin/python" -c 'import json; print(json.dumps({"status": "ready", "count": 3}))'
```
mktemp -d creates isolated workspace; -m venv runs the standard-library module; explicit interpreter path avoids activation; -c executes a small program; json.dumps serializes dictionary. Expected {"status": "ready", "count": 3}. Preserve workspace or remove only verified scratch directory. No pip install needed.

## Troubleshooting
If venv fails check matching python3-venv package and free space. Do not use sudo pip or remove OS Python. Verify actual interpreter path/version.

## Review
Explain why the tool is used, what inputs are needed, and what evidence the example can establish. Document actual versions and results only after execution. Examples are illustrative, not observed.

## References
- [Official project documentation](https://docs.python.org/3/tutorial/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

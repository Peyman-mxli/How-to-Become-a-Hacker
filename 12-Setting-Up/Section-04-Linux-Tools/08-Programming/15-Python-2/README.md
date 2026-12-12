# Python 2.7 (legacy) — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
An obsolete Python interpreter retained in historical security scripts. Python 2 reached end of life on January 1, 2020. It is not a supported choice for new work.

## Internal operation
Python interprets source into bytecode and executes it in a runtime. Python 2 differs from Python 3 in text/bytes handling, division, print syntax and dependency compatibility.

## Individual installation or legacy policy
**Do not install Python 2 on a normal system.** Legacy historical installation is intentionally not recommended; use maintained Python 3 via the companion chapter. See [official Kali legacy guidance](https://www.kali.org/docs/general-use/using-eol-python-versions/) for exceptional isolated compatibility needs.

## Practical example
```bash
command -v python2.7
python3 -c 'print(5 / 2, 5 // 2)'
```
First checks whether a legacy executable exists; no result means not found on PATH. The Python 3 example outputs 2.5 2: / true division and // floor division. Port old code to Python 3 rather than installing an unsupported interpreter. The historical Python 2 expression 5/2 with integers returned 2 by default.

## Troubleshooting
If a historical dependency genuinely requires Python 2, follow the official Kali legacy-runtime guidance in a dedicated offline disposable environment, never replace system Python. No installation recipe for unsupported runtime recommended.

## Review
Explain why the tool is used, what inputs are needed, and what evidence the example can establish. Document actual versions and results only after execution. Examples are illustrative, not observed.

## References
- [Official project documentation](https://www.python.org/doc/sunset-python-2/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

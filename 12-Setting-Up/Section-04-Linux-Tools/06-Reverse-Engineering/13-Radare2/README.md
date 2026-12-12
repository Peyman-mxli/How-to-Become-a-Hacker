# Radare2 (r2) — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A framework for examining executable formats, machine code and binary data. Static analysis inspects bytes without running the file; dynamic debugging executes under controlled conditions.

## How it works
It maps file bytes, parses headers and can disassemble instructions or analyze symbols. Disassembly is interpretation, not proof of runtime behavior. Work on known benign files.

## Individual installation
Use a supported owned Debian-family training system. Inspect before installing:
```bash
apt-cache policy radare2
apt-get -s install radare2
sudo apt install radare2
r2 -v
```
policy checks available/installed version; -s simulates dependency resolution; sudo elevates for actual changes; verification identifies availability. Only install if needed and available. Do not mix repositories; no installation executed.

## Practical example
```bash
rabin2 -I /bin/true
r2 -q -c 'iI; q' /bin/true
```
rabin2 -I prints binary metadata; r2 -q quiet mode, -c executes internal information command iI then quits. /bin/true is an existing local system executable used only for reading. Expect format, architecture and bitness metadata. If path differs, choose an owned benign executable. No modification or debugging.

## Troubleshooting and safe use
If package unavailable, official Radare2 releases/build docs are alternative; do not add mixed repos. Analysis of untrusted binaries requires isolation, even with parsers.

## Knowledge check
Explain the tool's inputs, output limits and prerequisites. Distinguish installation success from validation of an assessment. Record the observed result only after executing the approved example; expected outputs are illustrative.

## References
- [Project or maintained distribution documentation](https://book.rada.re/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

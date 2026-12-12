# Hashcat — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
Offline password recovery and auditing software. It evaluates candidate inputs against supported hash formats using CPU/GPU compute. Hashing is one-way, unlike reversible encryption; recovery is not guaranteed.

## How it works
A hash mode specifies algorithm and encoding. Compute backends (OpenCL/CUDA/HIP) and device drivers determine available acceleration. Salt and deliberately expensive password-hashing schemes limit large-scale guessing.

## Individual installation
Use a supported owned Debian-family training system. Inspect before installing:
```bash
apt-cache policy hashcat
apt-get -s install hashcat
sudo apt install hashcat
hashcat --version
```
policy checks available/installed version; -s simulates dependency resolution; sudo elevates for actual changes; verification identifies availability. Only install if needed and available. Do not mix repositories; no installation executed.

## Practical example
```bash
hashcat --version
hashcat -I
printf '%s' 'synthetic-training-text' | sha256sum
```
-I lists compute backend/device information, not passwords; printf emits fixed text without a newline; sha256sum computes a SHA-256 digest. Expected a version, device inventory (or backend error), and 64 hex characters. This illustrates deterministic hashing, not a password recovery attack. Compare digest after changing synthetic text.

## Troubleshooting and safe use
Missing compute devices: check official supported drivers and WSL constraints; do not install random GPU runtimes. Do not use real hashes or credentials. Prefer Argon2id or another appropriate password KDF in application design, not raw SHA-256.

## Knowledge check
Explain the tool's inputs, output limits and prerequisites. Distinguish installation success from validation of an assessment. Record the observed result only after executing the approved example; expected outputs are illustrative.

## References
- [Project or maintained distribution documentation](https://hashcat.net/wiki/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

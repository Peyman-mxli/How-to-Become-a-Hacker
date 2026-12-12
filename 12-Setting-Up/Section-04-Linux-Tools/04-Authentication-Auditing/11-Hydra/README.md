# THC Hydra — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A network authentication auditing utility supporting different protocols. Its purpose in an authorized assessment is to evaluate whether authentication controls withstand repeated invalid attempts.

## How it works
Protocol modules submit authentication requests and interpret replies. Rate limits, MFA, lockouts, and server behavior affect outcomes; unsuccessful or successful messages can be misinterpreted.

## Individual installation
Use a supported owned Debian-family training system. Inspect before installing:
```bash
apt-cache policy hydra
apt-get -s install hydra
sudo apt install hydra
hydra -h
```
policy checks available/installed version; -s simulates dependency resolution; sudo elevates for actual changes; verification identifies availability. Only install if needed and available. Do not mix repositories; no installation executed.

## Practical example
```bash
hydra -h
```
-h shows the local help without sending login requests. Read the supported protocol names and options, then design a fictional audit policy: maximum 3 test attempts, synthetic account, stop immediately on lockout, record event timestamps. Compare hypothetical expected logging with Windows Event 4625. No actual login attempt or password list is used.

## Troubleshooting and safe use
Do not test real accounts or collect credentials. A successful help command proves availability only. Unexpected service behavior would require approval and manual verification before any authorized assessment.

## Knowledge check
Explain the tool's inputs, output limits and prerequisites. Distinguish installation success from validation of an assessment. Record the observed result only after executing the approved example; expected outputs are illustrative.

## References
- [Project or maintained distribution documentation](https://www.kali.org/tools/hydra/)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

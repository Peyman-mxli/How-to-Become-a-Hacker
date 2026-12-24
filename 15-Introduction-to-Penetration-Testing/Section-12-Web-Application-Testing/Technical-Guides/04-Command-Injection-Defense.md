# OS command injection prevention

[Classroom](../README.md)

Command injection concerns untrusted data reaching a command interpreter or program argument in a way that changes intended behavior. Avoid shell execution when a library provides the required operation. Structured arguments can reduce shell parsing exposure, but arbitrary program options and unsafe path handling can remain dangerous.

Example: a hypothetical service needs to normalize a label for a display card; use a string library function instead of launching a system command. For a real system that must invoke a program, choose a fixed approved executable, validate strictly bounded arguments and privileges, avoid shell interpretation, apply resource controls and review the program's option semantics. An allowlist of operations is safer than accepting arbitrary command text.

Do not claim that removing a few punctuation characters or setting shell=False makes an entire command interface safe. Review path boundaries, environment and permissions. This lesson does not contain command-execution demonstrations or launch shell processes from user input. See [OWASP OS Command Injection Defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html).

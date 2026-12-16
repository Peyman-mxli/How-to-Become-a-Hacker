# 02 — Conditional Execution

[Module index](README.md) | [Expanded library](Section-02-Conditional-Execution/README.md) | [Commands](Tools/02-Conditional-Commands.md) | [Visual atlas](Assets/02-Conditional.svg) | [Interactive lab](Assets/02-Conditional.html)

## Objectives
Understand conditional control flow, interpreter selection, special variables, numeric comparisons, argument validation and a loop with a conditional observation. Source examples include if-only, if-elif-else and argument-count validation, followed by an iterative Base64 exercise.

## Shebang
The first line of a directly executable script can be #!/bin/bash; #! identifies an interpreter path. Explicit bash script.sh selects Bash independently of shebang. The source also shows #!/usr/bin/env python and #!/usr/bin/env perl. env finds a command through PATH; python3 is clearer for modern Python. Direct execution requires permissions and a compatible filesystem; source reads commands into current shell.

## Source argument guard
if [ $# -eq 0 ] tests argument count. [ is a command (test), with closing ] as a required argument. -eq compares integers. then starts success branch; echo -e interprets escapes; backslash-n newline, backslash-t tab. $0 is script invocation name; exit 1 terminates with nonzero status; else assigns domain=$1; fi ends condition. The expanded source uses elif [ $# -eq 1 ] to allow exactly one argument and rejects more than one. Count is not content validation; an empty quoted argument still counts.

## if-only and if-elif-else
The source tests value=$1 and [ $value -gt "10" ]; 5 produces no output, 12 prints greater-than message. -gt greater, -lt less. The source if/elif/else prints a nonnumeric message for equal-to-10 as well as nonnumeric input, incorrectly conflating them. HTB demonstrates integer expression expected for text input; the error is from test, not proof that else validates types. Missing arguments and unquoted expansions cause additional issues. Use explicit input checks and equality branch; see original safe numeric example. Only one matching branch executes; elif can repeat, else optional, nested if allowed. A condition may be any command or list with exit status; zero means success.

## Exercise concepts
The supplied exercise repeatedly encodes a variable with Base64 in a brace-expanded for loop. Base64 is reversible encoding, not encryption or hashing. echo appends a newline, GNU base64 wraps output by default at 76 columns, command substitution strips trailing newlines, and unquoted variable expansion splits whitespace before echo joins arguments. wc -m counts characters including any final newline supplied by echo. Changing quoting, printf, wrapping or count method may change the source exercise result. To observe a chosen iteration, compare loop counter after assignment, not before. Original exercise was executed in an isolated Linux environment; private numeric result provided in chat, not published. Public practice uses different data/iteration counts. No learner-side execution or HTB acceptance verified.

## References
GNU Bash manual https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html ; GNU Coreutils https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html ; https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html ; https://www.gnu.org/software/coreutils/manual/html_node/env-invocation.html .

# Software security and robustness

[Classroom](README.md)

Software assurance assesses code, build artifacts, firmware, operating systems and dependencies. Static analysis examines artifacts without executing the program; dynamic analysis runs the program in an isolated controlled environment. Reverse engineering studies structure of an authorized compiled artifact; fuzzing provides varied inputs to exercise robustness. A crash, memory consumption increase or warning is a symptom; evidence of security impact requires contextual analysis.

| Method | Strength | Limitation |
|---|---|---|
| Manual code review | Policy and data-flow reasoning | Limited coverage; review revision may differ |
| Static analysis | Broad source/artifact patterns | False positives and missing runtime behavior |
| Dynamic testing | Observed behavior for given input/build | Coverage limited to exercised code |
| Fuzzing | Unexpected input handling and invariants | Does not guarantee finding all defects |
| Dependency review | Known advisory and version context | Needs correct version/backport/build |
| Authorized binary analysis | Understand implementation without source | Rights, symbols and build may constrain results |

Input validation checks allowed size, type and domain; memory safety prevents invalid memory access; robust error handling avoids exposing secrets or leaving partial inconsistent state. A memory leak can reduce availability, not necessarily disclose information. Buffer overflow is a bounds violation, with consequences depending on conditions and mitigations. Treat all findings as candidates until verified.

Free tools can include Python unittest, Bandit, GDB and Ghidra for owned isolated training artifacts. This lesson's original optional example validates a simple CSV policy and rejects invalid entries; no malware, exploit construction or real binary testing. Incorporate findings into development and regression checks through [NIST SSDF v1.1](https://csrc.nist.gov/Pubs/sp/800/218/Final).

# Static, dynamic and robustness evidence

[Deep dives](../README.md)

Static analysis reasons over artifacts without executing the program. Dynamic analysis runs a given build under known inputs, observing behavior. Fuzzing is a method of supplying varied inputs, often automatically, in an owned controlled environment; it can find unexpected failures but not assure all code paths. Reverse engineering examines internals of permitted binaries; respect rights, scope and sensitive data.

A hypothetical parser might accept an impossible policy state where matches exceed observations. A static review finds missing validation; a controlled local test supplies a fictional invalid count and observes rejection after correction. This demonstrates the validation rule only. Memory leaks represent retained resources and can affect availability; an observed crash is not proof of exploitation. Document inputs, build, expected invariants and outcome, then write regression tests. See [NIST SSDF](https://csrc.nist.gov/Pubs/sp/800/218/Final).

# Software input robustness

[Examples](../README.md)

**Prerequisites:** existing Python and the included local [analyzer](../../Tools/Domain-Matrix.py), [synthetic CSV](../../Tools/domain-plan.csv). Inspect the source (static); run it against the supplied fixture (dynamic); use a disposable copy with an invalid domain or inconsistent measurement to test input rejection. Expected totals: 9 planned, 8 authorized, 5 observed, 4 matches, 1 mismatch, 3 pending, 1 excluded. Invalid input is rejected, not silently treated as pass. This is a benign data-validation test, not vulnerability exploitation. **Troubleshoot:** interpreter/path/header/row validity. **Cleanup:** delete only disposable CSV copies and generated cache through your file manager.

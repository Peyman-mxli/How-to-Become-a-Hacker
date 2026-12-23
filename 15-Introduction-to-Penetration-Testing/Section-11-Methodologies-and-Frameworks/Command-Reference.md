# Command reference — read-only methodology matrix

[Classroom](README.md)

Use local Python 3 already installed, no elevated privileges. Run from this section folder. No target or network activity.

| Command | Explanation |
|---|---|
| `python3 --version` | Python interpreter; --version prints installed release |
| `python3 Tools/analyze_matrix.py Tools/mock-matrix.csv` | Script path plus positional fictional CSV path |
| `py -3 Tools/analyze_matrix.py Tools/mock-matrix.csv` | Windows launcher if available; -3 selects Python 3 |
| `python3 -m py_compile Tools/analyze_matrix.py` | -m runs standard-library module; syntax validation may create __pycache__ |
| `sha256sum Tools/mock-matrix.csv` | Digest of sample bytes; independent comparison detects input changes |
| `Get-FileHash -Algorithm SHA256 -LiteralPath .\\Tools\\mock-matrix.csv` | Choose SHA256 and exact local path in PowerShell |
| `Get-Content -LiteralPath .\\Tools\\mock-matrix.csv` | Read fixture, not modify it |

Optional exercise: review fixture, run validator, compare output. In a disposable copy remove an evidence ID from an observed row; expect exit code 2. Restore by discarding the temporary copy, not modifying the original. If file not found, confirm working directory. No network scanner, exploitation framework or installation is needed.

Expected synthetic output:

```text
Rows: 8
Planned: 2
Observed: 4
Inconclusive: 1
Excluded: 1
Non-excluded: 7
Evidence-attached coverage: 57.14%
```

The denominator includes planned and inconclusive rows; an observed row has an evidence reference but may be a negative or positive result. This is not a pass rate, an ATT&CK coverage claim, a compliance determination or learner progress. No PowerShell runtime testing is claimed.

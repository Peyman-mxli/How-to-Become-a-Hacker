# Command reference — optional offline analysis

[Classroom](README.md)

The source section contains no required commands. The supplemental commands analyze only the included original fictional CSV. Requirements: existing Python 3 (3.8+), local copy of this classroom, read permission. No dependencies, administrator rights or network access required.

## WSL Ubuntu or other Bash shell

Run from this classroom directory in your existing clone:

```bash
pwd
python3 Tools/Scenario-Analyzer.py Tools/scenarios.csv
python3 -m py_compile Tools/Scenario-Analyzer.py
```

| Token | Meaning |
|---|---|
| pwd | Prints current working directory; confirms relative paths resolve |
| python3 | Invokes Python 3 interpreter; verify with python3 --version if needed |
| Tools/Scenario-Analyzer.py | Relative path of the independent analyzer |
| Tools/scenarios.csv | Positional file input; no target or endpoint is accepted |
| -m py_compile | Runs the standard-library module to check syntax; creates a local __pycache__ bytecode directory |

For Windows PowerShell use `python .\Tools\Scenario-Analyzer.py .\Tools\scenarios.csv` in the same classroom, or `py -3` if your installed launcher supports it. PowerShell paths and Bash paths differ. No new installation is requested. Syntax check is not functional proof.

### Expected output from the included fixture (not evidence from HTB)
```text
Planned cases: 6
Observed: 4 (66.67% of planned)
Matching: 3 (75.00% of observed)
Mismatching: 1
Unmeasured: 2
Unmeasured IDs: S05, S06
```
The analyzer counts results independently of test labels. An unmeasured case does not pass; observed matches do not establish security beyond this synthetic dataset. The full output includes knowledge/perspective pairs.

Common errors: wrong directory, absent Python, malformed CSV columns, duplicate case IDs, unrecognized classifications or invalid observations. No data changes: a syntax check may generate bytecode, which can be removed from the disposable folder using your file manager.

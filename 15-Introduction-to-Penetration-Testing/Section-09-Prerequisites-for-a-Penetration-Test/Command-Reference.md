# Command reference — offline readiness evidence

[Classroom](README.md)

Use a terminal in this section folder. All examples act only on local synthetic files or print local runtime information. No target network actions. No third-party dependencies or paid tools. These are optional, not HTB graded steps.

| Command | Meaning |
|---|---|
| `python3 --version` | Print installed Python version; --version exits without running a script |
| `python3 Tools/analyze_readiness.py Tools/mock-readiness.csv` | Run Python 3 with the analyzer and fictional input path |
| `python3 -m py_compile Tools/analyze_readiness.py` | -m selects the standard library module; checks syntax and may create a local __pycache__ |
| `date -u +%FT%TZ` | -u UTC, %F date, %T 24-hour time, Z literal UTC marker in Bash |
| `sha256sum Tools/mock-readiness.csv` | Compute SHA-256 on the sample bytes in GNU/Linux; compare with independently trusted digest |
| `Get-FileHash -Algorithm SHA256 -LiteralPath .\\Tools\\mock-readiness.csv` | PowerShell: choose SHA256 and use a literal path without wildcard expansion |
| `(Get-Date).ToUniversalTime().ToString('o')` | PowerShell: express current time in UTC ISO 8601 round-trip format |
| `Get-Content -LiteralPath .\\Tools\\mock-readiness.csv` | PowerShell: display the local sample without editing it |

On Windows where the Python launcher is installed, use `py -3 Tools/analyze_readiness.py Tools/mock-readiness.csv`. In a different directory, adjust paths. A missing Python runtime is not evidence of readiness failure; it simply means this optional task was not executed. Do not install anything for a non-required exercise.

Expected synthetic analyzer output:

```text
Gates: 9
Pass: 5
Pending: 3
Fail: 1
Decision: HOLD
```

HOLD means that the fictional checklist is incomplete or failed, not a real-world legal decision. Even all PASS indicates evidence for human review, never automatic authorization. PowerShell syntax is provided for reference, not executed here. No real sensitive evidence should be placed in this folder.

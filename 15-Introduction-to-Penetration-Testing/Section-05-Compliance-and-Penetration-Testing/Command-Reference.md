# Optional free local commands

[Classroom](README.md)

From this section's directory, with preinstalled Python 3 (standard library only), use the fictional register:

```bash
python3 Tools/analyze_calendar.py Tools/mock-calendar.csv --as-of 2026-12-23
python3 Tools/analyze_calendar.py --help
python3 -m py_compile Tools/analyze_calendar.py
sha256sum Tools/mock-calendar.csv
```

- `python3` selects interpreter; script path is the program; CSV path is positional input; `--as-of` supplies a reproducible reference date in YYYY-MM-DD. The analyzer compares already approved fictional due dates, not legal deadlines. Invalid records exit nonzero; no file edits or network access.
- `--help` prints arguments and exits; it does not analyze data. `-m py_compile` runs the Python module to check syntax and may create `__pycache__`; clean generated cache in a file manager if desired.
- `sha256sum` computes a file digest (GNU coreutils); compare to a trusted digest to verify byte identity, not truth or compliance. PowerShell alternative: `Get-FileHash -Algorithm SHA256 -Path Tools/mock-calendar.csv`. Windows Python Launcher alternative: `py -3 Tools/analyze_calendar.py Tools/mock-calendar.csv --as-of 2026-12-23`.

Expected fictional classification in [classroom](README.md). If missing interpreter, read/calculate manually; no installation required. On malformed input check headers, dates (exact format), statuses, unique IDs and completion evidence. Remove only temporary generated files. No required learner lab.

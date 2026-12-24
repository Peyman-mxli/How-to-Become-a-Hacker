# Command reference — local defensive regression checks

[Classroom](README.md)

Optional. In section directory using WSL Bash or Windows PowerShell, use installed Python 3; standard library only. The sample never opens a network socket or invokes a shell command and the SQLite database is in memory.

| Command | Explanation |
|---|---|
| `python3 --version` | Show interpreter version |
| `python3 Tools/check_web_controls.py Tools/mock-web-cases.json` | Interpreter, script path and local JSON fixture argument |
| `py -3 Tools/check_web_controls.py Tools/mock-web-cases.json` | Optional Windows Python launcher, -3 selects Python 3 |
| `python3 -m py_compile Tools/check_web_controls.py` | Run standard library compiler module; may write __pycache__ |
| `sha256sum Tools/mock-web-cases.json` | Compute fixture SHA-256, compare before and after |
| `Get-FileHash -Algorithm SHA256 -LiteralPath .\\Tools\\mock-web-cases.json` | PowerShell: hash exact path without wildcard processing |

Expected output for provided sample:

```text
PASS SQL-01
PASS SQL-02
PASS SQL-03
PASS TXT-01
PASS TXT-02
PASS AUTH-01
PASS AUTH-02
PASS AUTH-03
PASS AUTH-04
PASS AUTH-05
Passed: 10/10
```

SQL-01–03 demonstrate bound query values and no match; TXT-01–02 show escaping of ordinary text and literal punctuation; AUTH-01–05 compare fictional permission decisions. PASS means the toy function produced the expected result, not a real vulnerability was tested. Exit code 1 indicates failing expected result; 2 invalid input. Optional: copy JSON into a temporary file, change one expected boolean, run the validator against that copy and expect a failed assertion result. Discard the temporary copy afterward, leaving the original unchanged. No proxy setup, target, server, paid software or administrator access needed. PowerShell commands documented but not executed.

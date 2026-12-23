# Command reference — local skill checks

[Classroom](README.md)

Optional only. Work in the section folder in WSL Ubuntu or PowerShell. Do not publish real machine/user information. These commands do not target any network service or alter system settings.

| Command | Token meanings and interpretation |
|---|---|
| `pwd` | Print current directory in Bash; identifies working context |
| `id` | Show current UID/GID and groups; does not establish permission for external systems |
| `uname -s` | uname reports system information; -s selects kernel name, e.g. Linux in WSL |
| `Get-Location` | PowerShell Get verb, Location noun: current provider path |
| `Get-Process -Id $PID` | Get-Process returns process objects; -Id filters numeric ID; $PID is current PowerShell process ID |
| `python3 --version` | Print Python runtime version, no script |
| `python3 Tools/analyze_skills.py Tools/mock-skills.csv` | Python interpreter, script, one positional local CSV path |
| `py -3 Tools/analyze_skills.py Tools/mock-skills.csv` | Optional Windows launcher if installed; -3 selects Python 3 |
| `python3 -m py_compile Tools/analyze_skills.py` | -m runs module; compile checks syntax and may create __pycache__ |
| `sha256sum Tools/mock-skills.csv` | SHA-256 of sample bytes, compare with a separately trusted digest |
| `Get-FileHash -Algorithm SHA256 -LiteralPath .\\Tools\\mock-skills.csv` | PowerShell algorithm selection; literal path prevents wildcard expansion |

**Optional offline lab:** read the CSV and expected schema. Run the analyzer if Python is already installed. Compare the output below; it is fictional, not the learner's skill record. Interpret each count as records with that status; a studied row is not a practical result. For validation, copy the fixture into a temporary classroom folder, edit the copy to remove a required evidence reference, and expect exit code 2 with a clear error. Keep the original fixture unchanged and remove your temporary copy only when finished. If the shell reports path not found, confirm location and use the correct relative/absolute path. No root/admin privileges, installation or paid tools needed.

```text
Skills: 9
Pending: 3
Studied: 3
Practiced: 3
Documented or practiced: 6/9
Practiced only: 3/9
```

A synthetic score does not mean the learner has these competencies. No PowerShell execution or live target required.

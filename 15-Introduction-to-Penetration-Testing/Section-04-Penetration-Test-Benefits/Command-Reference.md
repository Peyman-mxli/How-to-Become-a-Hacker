# Free local command reference

[Classroom](README.md)

These optional commands examine only bundled fictional records. No network activity, privileges, installation requirement or live data. Run from this section folder. Python 3 standard library is sufficient.

```bash
python3 Tools/analyze_controls.py Tools/mock-controls.csv
sha256sum Tools/mock-controls.csv
python3 -m py_compile Tools/analyze_controls.py
```

- `python3` invokes the interpreter; first path names the analyzer script; second path is its input CSV argument. It reads records and writes summary to stdout. Invalid input returns nonzero status. Windows alternative: `py -3 Tools/analyze_controls.py Tools/mock-controls.csv` (when Python Launcher is installed). Expected summary is described in [classroom](README.md).
- `sha256sum` computes the SHA-256 digest of the supplied file argument (GNU coreutils available on many Linux systems). Compare digests only for the same bytes; a matching digest does not establish truth. PowerShell alternative: `Get-FileHash -Algorithm SHA256 -Path Tools/mock-controls.csv`; the cmdlet computes the digest, `-Algorithm` selects SHA256, `-Path` supplies the file.
- `-m py_compile` runs the standard library compilation module on the specified Python script. Syntax success does not prove logic; it may create a local `__pycache__` directory. Remove that generated directory through the file manager if desired; do not delete the source.

If command not found, use an existing Python 3 installation or read the CSV manually; no paid tools needed. If the file is missing, check working directory. If validation fails, check headers, IDs and status values. Input is read-only. No learner execution required.

# Local command reference — safe evidence handling

[Classroom](README.md)

Only local synthetic files. Python 3 and Bash or PowerShell already installed are sufficient. These commands never authorize real testing.

## Run the scope decision analyzer

From the classroom folder:
```bash
python3 Tools/analyze_ethics.py Tools/mock-decisions.csv
```
- `python3`: invokes the installed interpreter (Python 3); on Windows use `python` or `py -3` as available.
- `Tools/analyze_ethics.py`: relative path to the read-only educational script.
- `Tools/mock-decisions.csv`: positional input file; the script validates its fixed schema.
Expected seven fictional records: 2 proceed, 2 pause, 1 deny, 2 stop. Inspect each reason, not just counts. A proceed classification is a toy model, not authority. Invalid input exits nonzero and reports an error on stderr.

## UTC and integrity

```bash
date -u +'%Y-%m-%dT%H:%M:%SZ'
sha256sum Tools/mock-decisions.csv
```
`date` reports current time; `-u` UTC; `+` sets format, %Y/%m/%d calendar fields, %H/%M/%S time fields and literal T/Z delimiters. Output is time of command execution, not proof of when another event happened. `sha256sum` computes SHA-256 over file bytes; positional argument is the fictional file path; output pairs digest with filename. It does not establish provenance or protect confidentiality.

```powershell
(Get-Date).ToUniversalTime().ToString("o")
Get-FileHash -Algorithm SHA256 -LiteralPath 'Tools/mock-decisions.csv'
```
`Get-Date` returns a DateTime; method calls convert and format UTC as round-trip ISO 8601. `Get-FileHash` reads file data; `-Algorithm SHA256` selects digest; `-LiteralPath` avoids wildcard expansion. No admin privileges needed if readable. No real client files or destructive deletion commands are used.

## Safe local review

```bash
git status --short
git diff --stat
```
Run only inside a repository you are authorized to inspect. `status` shows worktree/index state; `--short` condenses it. `diff --stat` summarizes unstaged tracked changes, not untracked file contents; review actual staged contents separately with `git diff --cached` before publishing. Never assume a clean working tree means secrets are absent from history. No commit/push is required for optional practice.

Troubleshooting: missing file means verify current folder and file path; interpreter absent means use existing Python on another local environment or the offline HTML rather than purchasing or installing tools. No cleanup of system files needed.

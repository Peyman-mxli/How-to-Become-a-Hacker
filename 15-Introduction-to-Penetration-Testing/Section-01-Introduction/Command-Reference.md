# Command reference — local evidence only

[Classroom](README.md)

Section 1 introduces methodology, not mandatory commands. These supplemental free commands operate on fictional files in a local workspace. They do not scan, contact a remote service, change system security settings or validate an actual vulnerability.

## WSL Ubuntu (Bash)

```bash
mkdir -p "$HOME/pt-intro-demo"
cd "$HOME/pt-intro-demo"
printf '%s\n' 'fictional evidence: expected deny, observed allow' > sample.txt
date -u '+%Y-%m-%dT%H:%M:%SZ'
sha256sum sample.txt > sample.sha256
sha256sum -c sample.sha256
```

| Token | Meaning / caveat |
|---|---|
| mkdir | Creates directory; -p allows an existing directory and creates missing parents |
| "$HOME/pt-intro-demo" | Quoted local path expands HOME safely; use a fresh folder |
| cd | Changes current shell directory; confirm before creating files |
| printf '%s\\n' | Prints one string argument followed by newline; shell quotes retain backslash |
| > | Shell redirection creates or truncates file; use only disposable files |
| date -u | UTC; format +%Y etc. selects ISO-like output; literal Z signifies UTC |
| sha256sum sample.txt | Reads bytes and prints SHA-256 digest with filename |
| sha256sum -c | Checks listed file against digest list; expected `sample.txt: OK` |
 
If the file is missing, inspect the current directory with `pwd` and list with `ls -l`. Read access suffices for hashing; no sudo needed. The same file content with different newline encoding may hash differently. The digest list must be protected independently if used for evidence. Avoid writing over valuable files.

## Windows PowerShell

```powershell
Get-Date -Format o
Get-FileHash -LiteralPath .\sample.txt -Algorithm SHA256
```

`Get-Date` gets system time; `-Format o` is round-trip format including offset, not automatically UTC. For UTC use `(Get-Date).ToUniversalTime().ToString("o")`. `Get-FileHash`: cmdlet; `-LiteralPath` treats file name literally; `-Algorithm SHA256` chooses the hash. Expected output shows algorithm, hash and path, not an authentication guarantee. Requires an existing disposable sample file and read permission. PowerShell and Bash are different shells.

## Git verification

```bash
git status --short
git diff -- README.md
git log -1 --oneline
```

Run only inside a local clone. `status --short` lists staged and unstaged state; `diff -- README.md` shows unstaged changes for this path (use `git diff --cached -- README.md` for staged changes). `log -1 --oneline` displays one abbreviated commit. None proves that a remote branch matches; use actual main-branch readback for published files.

Cleanup: remove disposable sample files through your file manager only after review; no real evidence is involved. Commands and outputs in this chapter are illustrative, not learner results.

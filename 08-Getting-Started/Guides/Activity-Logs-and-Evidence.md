# Activity logs and evidence integrity

[Lesson](../03-Staying-Organized.md). Log actual date/time/zone, target alias, authorized action, tool/version, parameters, actual observations, evidence ID, next step and limitations. Avoid recording secrets in shell history or logs. Minimal evidence; preserve originals in approved storage, create separate redacted copy and document relationship. Evidence trace EVD-001 -> EDU-001 -> report. Record collection date, collector, source, storage, transfer/access record, hash and retention obligation. Hash is not proof of origin or time. Formal chain of custody may require organization-specific controls.

UTC:
```bash
date -u '+%Y-%m-%dT%H:%M:%SZ'
```
```powershell
[DateTime]::UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
```
-u selects UTC; format tokens specify fields; Z denotes UTC. Example 2026-11-29T09:00:00Z is fictional.
```bash
sha256sum evidence.txt > evidence.sha256
sha256sum -c evidence.sha256
```
```powershell
Get-FileHash -Path .\evidence.txt -Algorithm SHA256
```
Use disposable local evidence example; > overwrites the named manifest; -c checks trusted digest. -Path file, -Algorithm SHA256 digest choice. If mismatch, preserve original and investigate, don't silently regenerate trusted baseline. If file missing, inspect pwd/Get-Location and actual filename; compare exact bytes, line endings and encodings. No commands executed. [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final). [Activity/evidence template](../Templates/03-Assessment-Workspace.md). Test projects with synthetic data; never export actual student records.
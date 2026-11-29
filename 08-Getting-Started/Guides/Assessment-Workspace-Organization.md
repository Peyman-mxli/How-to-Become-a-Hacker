# Assessment workspace organization

[Lesson](../03-Staying-Organized.md). EPT tests approved external exposure; IPT tests approved internal perspective. Separate client and engagement workspaces, approved scope, scans, logs, tools and evidence. A credentials directory is not a vault: store references, use approved encrypted storage and access controls. Never mix clients. Use local private storage outside public repository and unauthorized sync locations.

```text
Projects/
└── Acme Company/
    ├── EPT/
    │   ├── evidence/
    │   │   ├── credentials/
    │   │   ├── data/
    │   │   └── screenshots/
    │   ├── logs/
    │   ├── scans/
    │   ├── scope/
    │   └── tools/
    └── IPT/
        ├── evidence/
        │   ├── credentials/
        │   ├── data/
        │   └── screenshots/
        ├── logs/
        ├── scans/
        ├── scope/
        └── tools/
```

Bash on existing WSL2:
```bash
mkdir -p "$HOME/Projects/Acme Company"/{EPT,IPT}/{evidence/{credentials,data,screenshots},logs,scans,scope,tools}
find "$HOME/Projects/Acme Company" -type d | sort
tree "$HOME/Projects/Acme Company"
```
Bash brace expansion generates both assessments and seven leaf folders per assessment, -p creates parents and tolerates existing directories. find -type d lists directories, sort orders output; tree optional, do not install today. PowerShell:
```powershell
$client = Join-Path $HOME "Projects\Acme Company"
$assessments = @("EPT", "IPT")
$folders = @(
    "evidence\credentials",
    "evidence\data",
    "evidence\screenshots",
    "logs",
    "scans",
    "scope",
    "tools"
)
foreach ($assessment in $assessments) {
    foreach ($folder in $folders) {
        $path = Join-Path $client "$assessment\$folder"
        New-Item -ItemType Directory -Path $path -Force |
            Out-Null
    }
}
tree.com "$HOME\Projects\Acme Company" /A
```
Join-Path, arrays, nested foreach, -ItemType Directory and -Force create paths; Out-Null suppresses ordinary output. Check paths first; no actual execution claimed.

For larger engagements organize by host alias with separate notes/scans/screenshots; central findings and reports. Use YYYY-MM-DD_sequence_target_description.ext, evidence ID, finding ID and report versions; UTC where appropriate. Original trace: web-server-01 -> EVD-001 -> EDU-001 -> report. If folder creation fails verify shell type, quoting, permissions and destination; never run with elevated privileges just to bypass a policy. Prefer empty fictional workspace. Keep original evidence immutable by procedure, separate sanitized derivatives. [Reusable workspace checklist](../Templates/03-Assessment-Workspace.md). Apply to UniTrack and ProTrack-MX only in authorized synthetic staging; no real findings asserted.
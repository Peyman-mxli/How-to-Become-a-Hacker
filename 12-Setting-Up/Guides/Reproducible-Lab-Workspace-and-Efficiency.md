# Reproducible Lab Workspace and Efficiency

[Lesson](../01-Introduction.md)

## Design for understanding, not tool count

A minimal baseline is a documented set of supported tools, operating-system versions and dependencies that meet learning goals. A repeatable workspace makes it easier to diagnose failures, update safely and restore work. Keep a dedicated training area separate from personal files and production repositories. An existing Windows plus WSL 2 environment is a useful starting point; verify actual versions and resources rather than assuming previous observations are current. A separately isolated VM may be needed for future security exercises. No installation or configuration change is necessary in this introductory section.

### Environment comparison

| Environment | Characteristics | Typical role |
|---|---|---|
| Windows host | Native Windows APIs and tools | PowerShell, Windows administration, development |
| WSL 2 | Managed lightweight Linux-kernel VM with host integration | Linux CLI learning and compatible development tools |
| Full VM | Separate guest operating system with configurable virtual hardware/network | Reproducible isolated guest exercises |
| Container | Process isolation and image-based packaging, commonly shared kernel | Repeatable application dependencies |
| VPS | Provider-operated virtual infrastructure | Explicitly approved remote resources; not required for free local learning |

Do not mistake a container or WSL for a secure boundary against arbitrary untrusted code. Resource limits, host integration, mounts, network mode and permissions matter.

## Optional practice B — Read-only baseline inventory

Run only on your own computer; commands are examples, not observed outputs. Windows PowerShell:
```powershell
$PSVersionTable | Select-Object PSVersion,PSEdition
Get-CimInstance -ClassName Win32_OperatingSystem | Select-Object Caption,Version
Get-CimInstance -ClassName Win32_ComputerSystem | Select-Object NumberOfLogicalProcessors,TotalPhysicalMemory
Get-PSDrive -PSProvider FileSystem | Select-Object Name,Used,Free
wsl.exe --list --verbose
```

PSVersionTable identifies the shell engine, not the Windows version. Get-CimInstance reads structured CIM classes; ClassName selects the class; Select-Object restricts the displayed fields. TotalPhysicalMemory, Used and Free are byte counts. NumberOfLogicalProcessors is not necessarily physical core count. The WSL executable lists registered distributions, their running/stopped state and WSL version; it does not install anything. If unavailable, record the limitation. Avoid publishing personal drive paths, hostnames or sensitive metadata.

For an already installed WSL/Linux environment:
```bash
cat /etc/os-release
uname -r
free -h
df -h .
command -v git
python3 --version
```

cat displays OS identification text; uname -r reports kernel release, not distro release; free -h presents memory in human-readable units; df -h . reports filesystem capacity for the current path; command -v resolves a command; --version reports the installed program version if available. WSL memory/resource observations describe the environment and may differ from physical host limits. Do not install missing tools simply to fill a list.

Expected result shape: OS name/version, shell version, CPU logical count, memory and storage, installed distro/version and tool availability. Exact numbers depend on the computer. If a command fails, document the shell and error rather than inventing output.

## Optional practice C — Build a harmless reproducibility record

Use a new temporary directory, ordinary user privileges, no network access. All outputs illustrative.
```powershell
$root = Join-Path ([IO.Path]::GetTempPath()) ("Setup-S01-" + [guid]::NewGuid().ToString("N"))
Test-Path -LiteralPath $root
```

Expected False. Join-Path combines path parts; GetTempPath resolves the OS temp directory; GUID creates a unique candidate. If True, stop.
```powershell
New-Item -ItemType Directory -Path $root -ErrorAction Stop
$manifest = Join-Path $root "baseline.json"
[pscustomobject]@{Purpose="Training baseline";ShellVersion=$PSVersionTable.PSVersion.ToString();RequiredTool="PowerShell";Status="Illustrative"} | ConvertTo-Json | Set-Content -LiteralPath $manifest -Encoding UTF8 -ErrorAction Stop
Get-Content -LiteralPath $manifest -Raw | ConvertFrom-Json | Select-Object Purpose,Status
Get-FileHash -LiteralPath $manifest -Algorithm SHA256
```

New-Item creates the directory; PSCustomObject holds structured fields; ConvertTo-Json serializes, Set-Content writes, Raw reads a single string, ConvertFrom-Json parses. Expect Purpose Training baseline, Status Illustrative. Hash output is a 64-hex-character digest, not proof of authenticity without a trusted reference. This harmless manifest contains no credentials or customer metadata. Inspect directory contents before cleanup:
```powershell
Get-ChildItem -LiteralPath $root -Force
```

If exactly baseline.json exists, remove only the created file and empty directory:
```powershell
Remove-Item -LiteralPath $manifest -ErrorAction Stop
Remove-Item -LiteralPath $root -ErrorAction Stop
Test-Path -LiteralPath $root
```

Expected False. Stop if unexpected files appear. Do not use recursive deletion.

## Tool inventory template

| Field | Example (fictional) | Why |
|---|---|---|
| Name and purpose | Text editor / notes | Avoid redundant tools |
| Version | Record actual value | Reproduce behavior |
| Source | Official vendor repository | Reduce supply-chain risk |
| Dependencies | Runtime, architecture | Prevent missing prerequisites |
| License | Record verified terms | Respect usage rights |
| Validation | Version check and benign sample | Confirm usable functionality |
| Owner/update plan | Learner / reviewed periodic updates | Keep baseline maintained |
| Recovery | Documented backup and restore test | Reduce downtime |

## Migration and efficiency

Inventory existing data and dependencies; create and test a backup; build replacement separately; validate representative harmless workflows; compare resource use and failures; switch only after confirming compatibility; retain old environment until approved disposal. Snapshots are convenient rollback points but not independent backups. Avoid copying secrets into a public repo or restoring old security weaknesses blindly.

Measure practical improvement with time to prepare, successful validation rate and time to recover, not number of tools installed. Start with the existing free stack. If a future lesson requires different resources, assess hardware, licensing and access then.

## Research references
Checked December 11, 2026:
- [NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final): assessment planning and technical testing.
- [NIST Rules of Engagement glossary](https://csrc.nist.gov/glossary/term/rules_of_engagement): authorization and constraints established before testing.
- [Microsoft — Comparing WSL versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions): WSL 2 uses a Linux kernel in a managed lightweight VM.
- [Docker — What is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/): container and image fundamentals.
- [OpenVPN — Access Server overview](https://openvpn.net/as-docs/installation-overview/): example of managed private-network access; product-specific pricing and deployment requirements not assessed.
- [HTB Setting Up](https://academy.hackthebox.com/course/preview/setting-up): course entry point; actual learner-supplied Section 1 is the source for this lesson.

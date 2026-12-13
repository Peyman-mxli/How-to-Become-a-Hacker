# Chocolatey and reviewed Windows automation

[Section 5](../05-Windows.md)

## What it does
Chocolatey reads package metadata, resolves dependencies, runs installers or scripts and tracks installation state. Community packages can wrap vendor binaries; approval labels alone do not guarantee trust. Check package scripts, publisher, signature/checksum, licenses and source. For installation use the current official setup page, not old embedded bootstrap. Existing WinGet or verified vendor installers may suffice.

The HTB historical bootstrap combines process execution policy relaxation, .NET SecurityProtocol with -bor 3072 (TLS 1.2 bitmask), WebClient.DownloadString and Invoke-Expression. -bor means bitwise OR; TLS protects transport but does not establish safe code; WebClient is legacy; iex executes a string. Do not use the combined download-and-run example or weaken protection. Review trusted installer separately.

## Optional lab C — inspect package metadata
```powershell
Get-Command choco,winget -ErrorAction SilentlyContinue
choco --version
choco source list
choco info vscode
winget --version
```

Run only available commands. Get-Command checks shell resolution; SilentlyContinue suppresses nonterminating missing-command errors. Version checks installation; source list shows configured sources; info retrieves package metadata (network-dependent). choco install NAME installs one reviewed package; choco upgrade NAME updates or can install missing software. Avoid -y, --force and global confirmation changes. RefreshEnv is Chocolatey-specific; opening a new terminal often refreshes PATH. No installation needed.

## packages.config illustration
```xml
<?xml version="1.0"?>
<packages>
  <package id="git" />
  <package id="vscode" />
</packages>
```
Manifest lists package IDs and optional versions. choco install packages.config reads it. Review each candidate and dependencies before running; not executed. Pin reviewed versions where appropriate, but maintain updates.

## Optional lab D — inventory-only PowerShell script
```powershell
$names = @('git','code','python','wsl','ssh','choco','winget','wt')
foreach ($name in $names) {
    $cmd = Get-Command $name -ErrorAction SilentlyContinue
    [pscustomobject]@{
        Name = $name
        Available = [bool]$cmd
        Source = if ($cmd) { $cmd[0].Source } else { 'Not on PATH' }
    }
}
```

Array names commands; foreach iterates; [bool] converts existence to Boolean; PSCustomObject creates structured output; first matching Source reports origin/path. Missing on PATH does not prove absence. No installs or launches. Keep private paths private. Source uses global allowGlobalConfirmation; failure could leave state enabled, so avoid it. Use opt-in reviewed installation, check native $LASTEXITCODE and actual versions.

## Optional lab E — benign Git provenance
```powershell
$root = Join-Path ([IO.Path]::GetTempPath()) ("Setup-S05-" + [guid]::NewGuid().ToString("N"))
git clone https://github.com/Peyman-mxli/How-to-Become-a-Hacker.git $root
git -C $root status --short
git -C $root log -1 --oneline
Get-ChildItem -LiteralPath $root
```

Requires Git and approved internet. Join-Path combines path, GUID gives unique destination; clone checks out repository, not execute contents; -C selects directory; status reports changes; log reports revision; Get-ChildItem lists files. Check exit status after clone; stop if failure. Expected clean checkout and actual revision. Keep copy or use approved exact-workspace cleanup. No source assessment script downloaded or executed. Review code and license before use.

## References
[Chocolatey setup](https://docs.chocolatey.org/en-us/choco/setup/), [install](https://docs.chocolatey.org/en-us/choco/commands/install/), [WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget), [Git clone](https://git-scm.com/docs/git-clone). Optional examples unexecuted.

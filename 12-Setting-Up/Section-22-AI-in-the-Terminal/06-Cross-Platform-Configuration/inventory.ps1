# Read-only inventory; no installation or configuration changes.
$ErrorActionPreference = 'Stop'
foreach ($name in @('python','git','docker','code','nvim','lms','wsh','warp-terminal')) {
    $cmd = Get-Command $name -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($cmd) { Write-Output "$name : available" }
    else { Write-Output "$name : not found on PATH" }
}
Write-Output 'Review installed applications separately; PATH absence is not proof of absence.'

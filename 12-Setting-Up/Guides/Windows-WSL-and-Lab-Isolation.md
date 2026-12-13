# Windows Terminal, WSL2 and lab isolation

[Section 5](../05-Windows.md) · [WSL2 deep dive](../Section-03-Virtualization/01-Operating-Systems/04-WSL2/README.md)

## Terminal vs shell
Windows Terminal is a GUI terminal emulator with tabs and profiles. PowerShell processes objects, CMD uses Windows command syntax, Bash uses Unix syntax. Terminal does not determine privileges or OS; selected shell does. Windows Terminal is available through official Store/install channels, and may already be installed. Get-Location (PowerShell), cd (CMD) and pwd (Bash) display working directory in their respective shells.

## WSL2
Real Linux kernel in managed lightweight utility VM. Windows filesystem mounts, networking and process interoperability are useful but reduce isolation; WSL is not an untrusted-code sandbox. Microsoft wsl --install is supported for new compatible hosts; don't reinstall working distributions. Source names Ubuntu, openSUSE Leap, SLES, Kali, Debian, Fedora Remix, Pengwin and Alpine. APT applies to Debian-derived distributions; zypper to SUSE; dnf to Fedora; apk to Alpine. Pengwin is WSL-oriented; verify current availability and license. Historical Store listings may be stale.

## Optional lab F — existing installation inventory
```powershell
wsl --status
wsl --list --verbose
wsl --list --online
```

Status reports configuration; verbose list reports registered distros/state/version; online requires internet and returns available names. For actual registered Ubuntu:
```powershell
wsl -d Ubuntu -- uname -r
```

-d selects distro, -- separates WSL options from Linux command, uname -r displays kernel release. Replace Ubuntu with actual registered name. No creation, conversion, restart or unregister. wsl --unregister deletes distro data; --shutdown interrupts running distros and can affect Docker. Do not use either for this exercise.

## Defender and lab boundaries
The source proposes excluding folders from antivirus scanning. Microsoft notes exclusions reduce protection. Do not add broad exclusions, disable protection or restore flagged tools on your daily-use host. Stop if detections occur and review legitimate provenance with authorized owner. Keep specialist exercises in approved disposable VM with private network, separate storage, no unnecessary host integration, current host protection and recovery plan.
```powershell
Get-MpComputerStatus | Select-Object AntivirusEnabled,RealTimeProtectionEnabled,AntivirusSignatureLastUpdated
```

Read-only health check. Availability and output depend on Defender and system policy. Does not change protection.

## Optional lab G — patch matrix on paper
Record fictional supported Windows guest and offline historical guest: version/build, applicable KB, support/license, clean snapshot name, benign compatibility check and recovery plan. Microsoft Update Catalog provides packages for particular builds and architectures; verify applicability. Source references MediaCreationTool.bat, HeiDoc tool, Chocolatey and Rufus for older media. Do not trust unverified old images. Rufus writes bootable media, potentially erasing selected USB. Prefer official media, don't bypass licensing, keep unsupported guests offline. Snapshot restore reverts later state, including updates; independent backups matter. No old VM, exploit or USB write needed.

## References
[WSL architecture](https://learn.microsoft.com/en-us/windows/wsl/about), [WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands), [Terminal install](https://learn.microsoft.com/windows/terminal/install), [Defender exclusions to avoid](https://learn.microsoft.com/en-us/defender-endpoint/common-exclusion-mistakes-microsoft-defender-antivirus), [Update Catalog](https://www.catalog.update.microsoft.com/). All labs unexecuted.

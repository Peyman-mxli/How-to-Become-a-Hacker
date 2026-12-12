# Oracle VirtualBox — installation and first VM

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## Purpose
VirtualBox is a hosted desktop virtualization product. Its manager creates, configures and runs VMs, assigns virtual disks and network adapters, and manages snapshots. The base package is open source; optional Extension Pack has separate terms.

## Windows host installation
1. Confirm x86-64 or other supported host architecture, free space and current Windows support. Existing WSL2/Docker use virtualization infrastructure; preserve it.
2. Download the correct Windows hosts installer from official VirtualBox Downloads, not Linux packages. Verify the downloaded installer's Authenticode signature and vendor source:
```powershell
Get-AuthenticodeSignature -LiteralPath "C:\path\to\VirtualBox-installer.exe" | Select-Object Status,SignerCertificate
```

Replace placeholder with actual file; check status and expected publisher, not just file name.
3. Close affected network-dependent work if installer needs networking driver changes. Run the verified installer; review components, destination and administrator prompts. Do not accept optional add-ons blindly. Finish and reboot only if requested.
4. Open VirtualBox Manager. Confirm version in Help/About. Do not disable Hyper-V/Memory Integrity to resolve compatibility problems; use existing supported configuration or defer.

## Native Linux host installation
On supported Ubuntu, inspect apt-cache policy virtualbox virtualbox-ext-pack. The HTB example uses sudo apt install virtualbox virtualbox-ext-pack -y; it changes packages and kernel networking/drivers and may display an independent license dialog. Prefer base package alone if sufficient and only on a supported native Linux host. WSL installation is not Windows installation.

## Create a guest
New → choose name and OS/ISO → allocate CPU/RAM → create new virtual disk → review settings → boot → install to dedicated guest disk → reboot. Example lightweight Linux guest: 2 vCPU, 2–4 GiB, 25–30 GiB disk, adjusted to vendor needs and host capacity. Use disconnected or private network as appropriate; NAT if approved outbound updates needed. Disable unnecessary shared clipboard/folders, drag/drop and USB passthrough. Do not attach physical disks.

## Working example
```powershell
$vbox = Get-Command VBoxManage -ErrorAction SilentlyContinue
if ($vbox) { & $vbox.Source --version; & $vbox.Source list vms }
```

Get-Command finds the executable on PATH; & invokes it. If absent, inspect official installation directory rather than reinstalling. list vms returns registered names and IDs; not necessarily running. Use list runningvms for active guests. Expected newly installed manager may list no VMs. In an existing guest run OS-specific verification; shut down gracefully.

## Troubleshooting
Network driver installation may momentarily disrupt connectivity; review installer warnings. VT-x unavailable may indicate firmware or hypervisor conflict; consult compatibility docs and keep existing security features. Guest won't boot: verify ISO and architecture. Slow: check resource contention. Uninstall only through supported host methods if requested; preserve VM disk data.

## Review
Where is VirtualBox installed? Host. Does Extension Pack install guest drivers? No. Does VDI contain whole VM configuration? No.

## References
- [Downloads](https://www.virtualbox.org/wiki/Downloads)
- [Installation guide](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html)
- [Working with VMs](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)

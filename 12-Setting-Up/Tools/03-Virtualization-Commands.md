# Section 3 — Virtualization command reference

[Lesson](../03-Virtualization.md)

| Command / token | Meaning and limitation |
|---|---|
| sudo | Execute with authorized elevated privileges |
| apt install virtualbox virtualbox-ext-pack -y | Source native Ubuntu package installation; modifies host; license and availability vary; not run |
| apt-cache policy virtualbox virtualbox-ext-pack | Show package candidates without installing |
| -y | Answer ordinary confirmation prompts affirmatively; not a blanket license acceptance |
| Get-CimInstance Win32_Processor | Read CPU and exposed capability metadata |
| Get-CimInstance Win32_ComputerSystem | Read host resource and hypervisor fields |
| Select-Object | Project named properties |
| wsl.exe --list --verbose | List existing WSL distros, state and version |
| Get-Command VBoxManage | Resolve CLI in PowerShell command search path |
| VBoxManage --version | Installed CLI version |
| VBoxManage list vms | Registered VMs |
| VBoxManage list runningvms | Running VMs |
| VBoxManage list extpacks | Installed host extension packs |
| VBoxManage showvminfo "Training-Guest" | Read settings for named existing training VM |
| VBoxManage clonemedium disk source.vdi copy.vmdk --format VMDK | Copy a disposable disk to a new format; verify source state and destination |
| VBoxManage showmediuminfo disk copy.vmdk | Inspect virtual medium metadata |
| Get-FileHash -Algorithm SHA256 -LiteralPath $iso | Compute image digest; compare to trusted vendor checksum |
| pveversion | Proxmox release information |
| lscpu | Exposed CPU features |
| free -h | Guest memory in readable units |
| df -h | Filesystem capacity |
| test -c /dev/kvm | Check KVM character device presence, not operational capability |
| qm list | List Proxmox VMs |
| pct list | List Proxmox containers |

All supplemental commands are unexecuted. Use correct shell, own approved system and actual installed versions. Never install to a physical disk by mistake, overwrite a valuable virtual disk or disable security controls simply to complete an optional lab.

## References (checked December 12, 2026)
- [Oracle VirtualBox 7.2 introduction](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Introduction.html)
- [Installation](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html)
- [Guest Additions](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/guestadditions.html)
- [Virtual machine settings](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)
- [Extension pack](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/configuring-virtualbox.html)
- [7.2 change log](https://docs.oracle.com/en/virtualization/virtualbox/7.2/relnotes/ChangeLog.html)
- [VBoxManage](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html)
- [Nested virtualization and Hyper-V](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/AdvancedTopics.html)
- [Oracle licensing FAQ](https://github.com/VirtualBox/virtualbox-website/blob/main/wiki/Licensing_FAQ.md)
- [Proxmox VE overview](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
- [Proxmox requirements](https://www.proxmox.com/en/products/proxmox-virtual-environment/requirements)
- [Proxmox downloads](https://proxmox.com/en/downloads/)
- [Microsoft WSL FAQ](https://learn.microsoft.com/en-us/windows/wsl/faq)
- [WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)

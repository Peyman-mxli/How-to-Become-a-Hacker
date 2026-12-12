# Free-first Windows laptop virtualization plan

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. All procedures and expected outputs are unexecuted examples for authorized disposable environments. No purchase or change to the learner's computer is required.

## Existing environment and decisions
Learner previously reported Windows 11, Ryzen 5 5500U, about 16 GB nominal RAM, WSL2 Ubuntu and Docker Desktop. These historical observations are not fresh measurements. The plan uses the existing stack first, one extra guest at a time, no new paid software or VPS. Windows Server evaluation is time-limited; separate Extension Pack license must be reviewed.

## Step 1 — Read-only baseline
```powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory,HypervisorPresent
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors,VirtualizationFirmwareEnabled
Get-PSDrive -PSProvider FileSystem | Select-Object Name,Free
wsl --list --verbose
Get-Command VBoxManage,docker -ErrorAction SilentlyContinue
```

CIM queries actual OS/CPU/system; TotalPhysicalMemory and Free are bytes, divide by 1GB in PowerShell for GiB; firmware flags can be affected by active hypervisor; WSL list confirms installed distros; Get-Command checks PATH, not all installed software. Keep raw host details private. If package manager currently busy in WSL, let it finish before further operations.

## Step 2 — Select the simplest environment
| Goal | Suggested first environment |
|---|---|
| Linux CLI | Existing Ubuntu WSL2 |
| Container basics | Existing Docker Desktop, if available |
| Kali desktop | One supported ordinary VM |
| Windows Server roles | One separate supported guest |
| Proxmox management and nested KVM | Conditional optional lab only after compatibility check |
| Data virtualization analogy | Existing Python/SQLite |

Do not install all products at once. Windows host hypervisor compatibility can vary; select supported VirtualBox/Workstation/Hyper-V based on actual OS edition and configuration. Keep Windows security settings intact. Source's apt VirtualBox command is for native Linux host, not WSL.

## Step 3 — Illustrative budget
On 16 GiB, reserve 8 GiB for host/current workloads, allocate at most one 4 GiB guest initially and leave 4 GiB arithmetic headroom; measure actual free capacity and workload before starting. An Ubuntu desktop or Windows Server guest may need more depending on release/workload; verify vendor minimums. Allocate dedicated dynamic disks, but ensure physical space for growth and snapshots. No fixed universal allocation. If memory insufficient, study conceptual examples without creating guests.

## Step 4 — Validate and document
Official media checksum and source; correct VM disk; approved private network; guest OS version; expected benign command output; controlled shutdown; snapshot/backup as appropriate. Record failures and limitations. Do not publish keys or sensitive logs. No optional practice is required in chat unless learner requests it. Never delete existing WSL distributions or alter Windows features to fix an optional lab.

## Troubleshooting
If current Ubuntu installation screen asks for Extension Pack license, declining optional license is reasonable if not needed; do not force package removal. Inspect dpkg --audit and package status after package process finishes. If existing work uses Docker, avoid wsl --shutdown as it may disrupt it. A new VM that fails to start is not reason to weaken security.

## Official references
- [VirtualBox installation](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html)
- [WSL compatibility](https://learn.microsoft.com/en-us/windows/wsl/faq)
- [Docker Windows FAQ](https://docs.docker.com/desktop/troubleshoot-and-support/faqs/windowsfaqs/)
- [Windows Server requirements](https://learn.microsoft.com/en-us/windows-server/get-started/hardware-requirements)

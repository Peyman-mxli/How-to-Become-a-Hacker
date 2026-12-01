# Windows CLI introduction command reference

[Introduction](../01-Introduction.md)

## Read-only examples (illustrative, not executed)

In CMD:

```cmd
whoami
hostname
ver
dir
tasklist | findstr /i notepad
powershell.exe -NoProfile -Command "Get-Alias"
```

In PowerShell:

```powershell
$PSVersionTable
Get-Location
Get-Command dir
Get-Alias
Get-Process | Where-Object Name -eq "notepad"
Get-Process | Select-Object Name, Id, CPU
Get-Process | Get-Member
cmd.exe /c ver
```

| Syntax | Meaning |
|---|---|
| tasklist | Windows process list |
| findstr /i | Case-insensitive text search |
| pipe operator | Pass results to the next command; semantics depend on shell |
| Where-Object | Filter objects based on a property or expression |
| -eq | Equality comparison |
| Select-Object | Select objects/properties |
| Get-Member | Inspect object members |
| Get-Command | Resolve command identity, including aliases |
| -NoProfile | Skip personal profiles |
| -Command | Execute supplied PowerShell command |
| cmd.exe /c | Run the specified command and exit |

Example object properties: Name=notepad, Id=1234, CPU=0.42 seconds. Synthetic data; output varies by system, permissions and running processes. In CMD the text filter may match other strings, and if Notepad is not running either filter can return no matching process. PowerShell native executable output does not automatically become a structured process object. Use full cmdlet names in durable scripts.

Interactive shell switching: run cmd.exe from PowerShell or powershell.exe from CMD; use exit to leave the nested shell. Use pwsh.exe only if modern PowerShell is already installed.

## SSH-only training scenario

The module uses Windows hosts accessed via SSH, unlike the previous RDP-based AD lab. No assigned host, password or connection request was supplied in this section. Do not spawn or connect until a later exercise requires it.

From existing PowerShell or Ubuntu WSL2 (replace placeholder with the assigned lab IP):

```bash
ssh -V
ssh htb-student@<IP-Address>
```

The first command checks the existing SSH client. The second starts an SSH session as htb-student. The angle-bracket placeholder is not literal command input. The default TCP port is 22 unless the lab specifies otherwise. A first connection commonly prompts to verify a host key fingerprint (not necessarily a certificate); compare with a trusted value if provided and do not bypass host verification. Enter the assigned password interactively; terminal password input normally is not echoed. Never publish temporary IPs, passwords, private keys or VPN profiles. Use the Academy VPN/Pwnbox only as needed for authorized targets. On Windows OpenSSH the default shell can be CMD or another configured shell. Identify the environment before choosing syntax, check whoami and hostname, and type exit when finished.

Troubleshooting order: verify assigned host and instance status; confirm network/VPN if required; check port and client; distinguish connection timeout/refusal from host-key warning or authentication rejection. A changed host key requires verification; do not blindly delete known_hosts or turn off checks. Do not change the remote SSH configuration or firewall merely to reach a training host. No SSH connection, installation, scan or configuration change was performed.

## References
- [CMD reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)
- [DOSKEY macros](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/doskey)
- [PowerShell pipelines](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipelines)
- [PowerShell aliases](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_aliases)
- [Windows PowerShell and modern PowerShell differences](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell)
- [OpenSSH overview](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_overview)
- [Windows OpenSSH configuration](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration)

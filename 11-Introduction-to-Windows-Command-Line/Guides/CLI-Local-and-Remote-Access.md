# Local and remote Windows access

[Section 2](../02-Command-Prompt-Basics.md)

## Access and authorization

Local access uses physical peripherals or a VM console; networking is not inherently required. Remote access requires a route, configured service, authentication and authorization. A remote session is not necessarily a graphical desktop. CMD inherits the caller's security context; launching it is not privilege elevation.

| Technology | Common port | Administrative purpose |
|---|---|---|
| Telnet | TCP 23 | Legacy text access, normally unencrypted; avoid for administration. |
| SSH | TCP 22 | Encrypted remote terminal. |
| PsExec | SMB TCP 445 commonly | Authorized remote process execution; permissions and service access matter. |
| WinRM | TCP 5985 HTTP / 5986 HTTPS | WS-Management remote administration. |
| RDP | TCP/UDP 3389 commonly | Remote graphical session. |
| Other protocols | Varies | Depends on tool and configured service. |

Ports are illustrative defaults, not proof that services are enabled. Restrict management reachability, use least privilege, strong authentication, appropriate encryption and logging. Avoid enabling unused protocols or weakening application control. A restriction on PowerShell alone does not cover all executable paths.

## References
- [CMD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)
- [DIR](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [CD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [WHERE](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/where)
- [Windows remote management](https://learn.microsoft.com/en-us/windows/desktop/winrm/installation-and-configuration-for-windows-remote-management)
- [PowerShell SSH remoting](https://learn.microsoft.com/en-us/powershell/scripting/learn/remoting/ssh-remoting-in-powershell-core)
- [Windows Recovery Environment](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-recovery-environment--windows-re--technical-reference)
- [BitLocker recovery](https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-recovery-guide-plan)

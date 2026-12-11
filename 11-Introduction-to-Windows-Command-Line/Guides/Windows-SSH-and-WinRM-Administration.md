# Windows SSH and WinRM administration

## Authorized remote administration

SSH provides encrypted shell access and can transport file operations. Windows OpenSSH is an optional component on many supported releases, and installed by default on Windows Server 2025; availability and state vary. The lesson shows inspecting capabilities with Get-WindowsCapability -Online and selecting OpenSSH entries, then installing missing components and configuring the sshd service. A client needs the client component and the receiving host needs the server; both are not inherently required on each machine. Installation and service/startup changes require authorization and may alter firewall exposure. In this already-provisioned lab do not reinstall or enable services. Windows OpenSSH commonly starts cmd.exe by default, but DefaultShell can be configured. Typing powershell from cmd.exe enters a Windows PowerShell shell. Native SSH shell access is different from PowerShell remoting over SSH, which requires a configured PowerShell 7 subsystem.

### Windows Remote Management

WinRM implements WS-Management. Windows PowerShell remoting commonly uses WSMan. The lesson presents the native quick-configuration operation, interactive sessions and identity tests. HTTP port 5985 and HTTPS port 5986 are standard listener defaults; both are not necessarily enabled simultaneously. Quick configuration can start/configure the service, create a listener and firewall exception; actual changes vary with OS, profiles and existing settings. The source example also changes remote local-account token policy; that is not universal and must not be treated as granting administrative rights to every local user. Authentication, endpoint ACLs, permissions and network policy still apply. Avoid broad TrustedHosts entries; TrustedHosts is not a guarantee of server identity. Prefer Kerberos with a valid domain hostname when appropriate or HTTPS with valid certificates, minimal endpoint privileges, scoped firewall rules and verified identity. WinRM HTTP does not automatically mean plaintext authenticated session traffic; authentication and message protection matter. Do not configure insecure authentication, disable protections or open listeners for this lesson.

Read-only checks on the assigned machine if desired:
```powershell
Get-Service -Name sshd,WinRM
Test-WSMan -ComputerName localhost
```

Test-WSMan checks the WSMan endpoint identity; it does not by itself establish an authenticated authorized PowerShell session. An authenticated test can use Negotiate with appropriate credentials. The source OS-version narrative differs from its displayed value, and a subsequent session prompt uses a different IP; rely on actual verified host identity and version. Enter-PSSession opens an interactive remote PowerShell session when the configured endpoint, authentication and permission requirements are satisfied; Exit-PSSession returns to the caller. Invoke-Command runs approved remote commands without an interactive session. For an authorized preconfigured test VM, use the known DNS hostname and a prompted credential rather than storing passwords in scripts. Microsoft notes WSMan remoting on current non-Windows PowerShell is limited; the historical Pwnbox example is not a universal Linux recipe. For cross-platform ordinary shell access use native SSH; structured SSH remoting requires compatible PowerShell and configured endpoints. Do not weaken authentication to make an example work.

### Assessment and scope

Three conceptual questions, 90 available XP. Private answers supplied from the exact provided source; no mandatory practical or acknowledgment question. No new SSH connection, live commands, network changes, port scan, remote access setup or dependency installation executed for this section. The source explicitly says initial remote access setup is not required in this module. Optional read-only practice can use the assigned lab, one command at a time, with no changes to configuration. Public notes do not publish verbatim assessment responses, temporary endpoints, credentials or real interface identifiers. Platform acceptance and earned XP not independently confirmed. Next section: web interaction using PowerShell, exact source pending.
## References
Official Microsoft Learn documentation consulted December 11, 2026:
- [NetTCPIP module](https://learn.microsoft.com/en-us/powershell/module/nettcpip/?view=windowsserver2019-ps)
- [Get-NetIPAddress](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipaddress)
- [Set-NetIPAddress](https://learn.microsoft.com/powershell/module/nettcpip/set-netipaddress)
- [New-NetIPAddress](https://learn.microsoft.com/en-us/powershell/module/nettcpip/new-netipaddress?view=windowsserver2025-ps)
- [WinRM installation and configuration](https://learn.microsoft.com/en-us/windows/desktop/winrm/installation-and-configuration-for-windows-remote-management)
- [WinRM security considerations](https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/winrm-security?view=powershell-7.6)
- [OpenSSH installation](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse)
- [OpenSSH server configuration](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration)
- [WSMan platform limitations](https://learn.microsoft.com/en-us/powershell/scripting/learn/remoting/wsman-remoting-in-powershell-core?view=powershell-7.4)
- [PowerShell SSH remoting](https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/ssh-remoting-in-powershell?view=powershell-7.6)

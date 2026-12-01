# Server Core and SConfig command reference

[Lesson](../13-Desktop-Experience-vs-Server-Core.md) · [Microsoft SConfig](https://learn.microsoft.com/en-us/windows-server/administration/server-core/server-core-sconfig)

SConfig (PowerShell) or historical SConfig.cmd opens text-based configuration menu on supported Windows Server. From Server 2022 it is PowerShell-based and normally autolaunches on Core. Older source shows VBScript. Requires local administrator and local/RDP sign-in; not supported in remote PowerShell sessions. Menu covers domain, name, accounts, networking, updates, remote management/RDP, activation and lifecycle. Do not choose state-changing options for lesson.

Read-only examples on authorized Windows Server:
~~~powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,BuildNumber
Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' | Select-Object ProductName,InstallationType
Get-WindowsFeature | Where-Object Installed | Select-Object Name,DisplayName
Get-WindowsCapability -Online | Where-Object Name -like 'ServerCore.AppCompatibility*' | Select-Object Name,State
Get-NetIPConfiguration
Get-Service | Where-Object Status -eq 'Running'
Get-WinEvent -LogName System -MaxEvents 10
Get-Volume
~~~
Get-WindowsFeature requires ServerManager module; capability query may require administrative access. No need to install FOD or RSAT. CMD: hostname, ipconfig /all, systeminfo, sc.exe query. No live commands performed.

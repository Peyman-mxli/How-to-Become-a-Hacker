# Read-only AD introduction commands

[Lesson](../01-Why-Active-Directory.md)

Optional references, not homework. Run local checks on your own Windows computer only:
~~~powershell
whoami
whoami /user
Get-CimInstance Win32_ComputerSystem | Select-Object Name,Domain,PartOfDomain
Get-Module -ListAvailable ActiveDirectory
~~~
Domain field may be workgroup name; check PartOfDomain. Get-Module lists availability without installing. On an authorized domain-connected Windows system with the AD module, access and connectivity:
~~~powershell
Get-ADDomain
Get-ADForest
Get-ADRootDSE
~~~
[Domain](https://learn.microsoft.com/powershell/module/activedirectory/get-addomain), [forest](https://learn.microsoft.com/powershell/module/activedirectory/get-adforest), [rootDSE](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adrootdse). These retrieve domain, forest and root directory metadata; do not alter membership or configuration. No real output collected. No RSAT installation, domain join, target scan or VPN required today. Do not assume the previous assessment target remains authorized or online.

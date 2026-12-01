# Read-only functionality inspection

[Lesson](../06-Active-Directory-Functionality.md)

Authorized domain-connected system with module, rights and connectivity only. Optional reference, no homework execution:
~~~powershell
Get-ADForest | Select-Object Name,ForestMode,SchemaMaster,DomainNamingMaster
Get-ADDomain | Select-Object DNSRoot,DomainMode,RIDMaster,PDCEmulator,InfrastructureMaster
Get-ADDomainController -Filter * | Select-Object HostName,OperatingSystem,IsGlobalCatalog,IsReadOnly
Get-ADTrust -Filter * | Select-Object Source,Target,Direction,TrustType,ForestTransitive,DisallowTransivity
w32tm /query /source
w32tm /query /status
~~~
-Filter * selects visible matching records; Select-Object limits properties. /query reads local Windows Time source/status. Trust direction relative to queried source. ForestMode and DomainMode identify functional levels, not server OS. No live commands, role transfers, time changes, trust creation or upgrades.

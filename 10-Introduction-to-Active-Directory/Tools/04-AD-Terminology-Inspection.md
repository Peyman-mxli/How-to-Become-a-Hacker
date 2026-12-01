# AD terminology inspection commands

[Lesson](../04-Active-Directory-Terminology.md)

Read-only references for authorized systems; not homework. Local token commands: whoami /user and whoami /groups. With AD PowerShell module, appropriate connectivity and rights:
~~~powershell
Get-ADForest | Select-Object Name,SchemaMaster,DomainNamingMaster
Get-ADDomain | Select-Object DNSRoot,RIDMaster,PDCEmulator,InfrastructureMaster
Get-ADDomainController -Filter * | Select-Object HostName,IsGlobalCatalog,IsReadOnly
Get-ADUser -Identity 'bjones' -Properties DisplayName,UserPrincipalName |
    Select-Object Name,DistinguishedName,ObjectGUID,SID,SamAccountName,UserPrincipalName
~~~
Identity example is fictional. -Identity accepts DN/GUID/SID/sAMAccountName for Get-ADUser. -Properties requests extra fields; Select-Object chooses output. dsa.msc and adsiedit.msc are management consoles, not tasks to execute. Historical nbtstat -A ip-address is remote NetBIOS name-table lookup; no remote discovery needed. No changes or live output. No install.

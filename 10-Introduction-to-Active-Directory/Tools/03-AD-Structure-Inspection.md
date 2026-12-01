# Read-only AD structure inspection

[Lesson](../03-Active-Directory-Structure.md)

Optional commands, not homework. Use only with authorization, appropriate ActiveDirectory module and connectivity.

~~~powershell
Get-ADForest | Select-Object Name,RootDomain,Domains,ForestMode
Get-ADDomain | Select-Object DNSRoot,ParentDomain,DomainMode
Get-ADOrganizationalUnit -Filter * | Select-Object Name,DistinguishedName
Get-ADTrust -Filter * | Select-Object Source,Target,Direction,TrustType,ForestTransitive,DisallowTransivity
~~~

Get-ADForest and Get-ADDomain describe logical structure and functional levels; Get-ADOrganizationalUnit lists permitted OU records; Get-ADTrust lists visible trust objects, not a guarantee of authentication or resource access. -Filter * matches objects visible in search scope. Select-Object limits displayed properties. Trust direction is relative to the source domain. No output collected. No installation, domain join, trust creation or configuration change.

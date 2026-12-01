# Read-only protocol reference

[Lesson](../07-Kerberos-DNS-LDAP-MSRPC.md)

## Optional read-only tools

Examples are educational, not mandatory; do not query an unrelated domain or reuse prior lab IP. Local inspection on owned Windows:
~~~powershell
ipconfig /all
klist
Get-DnsClientServerAddress -AddressFamily IPv4
~~~
klist displays cached ticket metadata, not passwords; do not publish live identity/ticket information. On approved domain-connected Windows, the AD module and authorized connectivity are prerequisites for Get-ADRootDSE (directory service metadata). DNS commands above are conceptual, use approved DNS namespace only. WSL2 optional local tool check: command -v dig; no install required. No commands executed. No Nmap scan needed; course mentions port discovery but port alone is not identity proof.

~~~powershell
nslookup corp.example
nslookup 192.0.2.10
nslookup dc01.corp.example
nslookup -type=SRV _ldap._tcp.dc._msdcs.corp.example
Resolve-DnsName -Name '_ldap._tcp.dc._msdcs.corp.example' -Type SRV
~~~

Fictional examples, no real DNS query executed.

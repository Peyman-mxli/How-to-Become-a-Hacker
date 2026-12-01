# AD DNS and service discovery

[Lesson](../07-Kerberos-DNS-LDAP-MSRPC.md)

## DNS

Domain Name System resolves names and supports AD DC discovery and replication. A/AAAA records map hostnames to IPv4/IPv6; PTR records map addresses to names; SRV records advertise service endpoints with priority, weight, port and target hostname. DC Locator uses service-location records (e.g. _ldap._tcp.dc._msdcs.corp.example) and host resolution; further selection/availability checks apply. Dynamic DNS updates can keep records current; secure updates help protect directory-integrated zones. Wrong or stale records cause discovery/communication problems. DNS port 53 TCP and UDP. Original 512-byte UDP limit is historical without EDNS; EDNS permits larger UDP responses, and truncation can trigger TCP retry. TCP is not only a fallback.

The course shows forward lookup of the domain, reverse lookup of a DC address and forward lookup of a host; example outputs indicate a single DNS address and named DC. A domain apex lookup does not guarantee a complete DC inventory. Use SRV records for service discovery. The supplied public-site example illustrates DNS response then HTTP request. Repository examples use documentation-only addresses/names, not actual HTB target data.

~~~powershell
nslookup corp.example
nslookup 192.0.2.10
nslookup dc01.corp.example
nslookup -type=SRV _ldap._tcp.dc._msdcs.corp.example
Resolve-DnsName -Name '_ldap._tcp.dc._msdcs.corp.example' -Type SRV
~~~

Illustrative expected output (not observed): DNS server 192.0.2.53, domain/host A record 192.0.2.10, PTR dc01.corp.example, SRV target dc01.corp.example port 389. Actual results depend on approved DNS zones and record availability. The names above are reserved examples, not intended live targets. The source suggests separate DNS-focused modules for deeper study.

[RFC 7766](https://www.rfc-editor.org/info/rfc7766/) · [DC SRV records](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/verify-srv-dns-records-have-been-created)

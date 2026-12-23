# Correlate DNS transactions

[Examples index](../README.md)

Prerequisite: companion original generator and verifier, running in a private directory. The expected results describe only training.pcap.

```bash
tcpdump -nn -vv -r training.pcap 'port 53'
tshark -n -r training.pcap -Y 'dns.flags.response == 0' -T fields -e ip.src -e ip.dst -e dns.id -e dns.qry.name -e dns.qry.type
tshark -n -r training.pcap -Y 'dns.flags.response == 1' -T fields -e ip.src -e dns.qry.name -e dns.a -e dns.aaaa -e dns.cname
```
Queries originate from documentation-range client 192.0.2.10 and responses from resolver 192.0.2.53. Three request-response pairs: portal.example A → 198.51.100.20; portal.example AAAA → 2001:db8::20; alias.example CNAME → portal.example. Transaction IDs 0x3000 through 0x3002 and reversed endpoints support correlation. These fictional domains are never queried live. No claim that resolver is authoritative.

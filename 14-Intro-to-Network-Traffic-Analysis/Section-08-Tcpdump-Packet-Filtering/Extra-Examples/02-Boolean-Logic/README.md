# Boolean grouping and negative selection

[Examples index](../README.md)

Prerequisite: generate mixed.pcap using the Section 7 original offline tool.

```bash
tcpdump -nn -r mixed.pcap 'udp or icmp' | wc -l
tcpdump -nn -r mixed.pcap 'not icmp' | wc -l
tcpdump -nn -r mixed.pcap '(tcp or udp) and port 9000' | wc -l
tcpdump -nn -r mixed.pcap 'tcp or (udp and port 9000)' | wc -l
```
Expected: 4, 7, 2, 7. The third expression makes the port requirement apply to both transports. The fourth permits all TCP regardless of ports. Write the two expressions in plain English before executing. If the shell complains about parentheses, ensure single quotes surround the entire expression. Reusing the original file requires no cleanup.

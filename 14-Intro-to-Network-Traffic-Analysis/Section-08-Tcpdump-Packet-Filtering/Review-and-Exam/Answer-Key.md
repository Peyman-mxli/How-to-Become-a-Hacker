# Explained model answers — Section 08

[Exam](Exam.md) | [Classroom](../README.md)

5 marks per item: 3 for the core claim and 2 for explanation/limitations or accurate syntax. Accept technically equivalent formulations.

## 1. Explain the consequence of running a restrictive filter during capture compared with reading a previously retained original.

Live capture does not retain packets rejected by the filter; offline selection changes the view, not original bytes. Preserve originals, export separately.

## 2. Write a BPF for IPv4 packets sent by 192.0.2.10 to destination TCP port 8080.

ip and src host 192.0.2.10 and tcp dst port 8080. Each qualifier constrains a distinct field; replies use the reverse direction.

## 3. A client sends to a server at TCP/8443 and receives a reply. Compare source-port and unqualified port filters.

tcp src port 8443 selects packets sent with that source port, typically replies. tcp port 8443 matches both endpoints and both flow directions.

## 4. Distinguish ip proto 17, udp and udp[17].

ip proto 17 checks the IPv4 Protocol field; udp selects UDP with supported network headers; udp[17] reads a byte at offset 17 if accessible; it is not a protocol identifier.

## 5. Does a TCP/443 match prove HTTPS? Explain two reasons.

No; any application can use that port, and HTTP/3 commonly uses UDP/443. Corroborate with available handshake/endpoint/inventory evidence.

## 6. A capture contains packets with lengths 63, 64 and 65 bytes. Which match less 64 and len < 64?

less 64 selects 63 and 64; len < 64 selects 63 only. Named filters are inclusive; length is the reported packet length, not application payload.

## 7. Compare (tcp or udp) and port 9000 with tcp or (udp and port 9000).

First requires port 9000 for either TCP or UDP. Second matches any TCP plus UDP using port 9000; parentheses communicate the scope.

## 8. Explain how to exclude both IPv4 and IPv6 ICMP.

not (icmp or icmp6). Negating only icmp leaves ICMPv6 and other protocols.

## 9. Does flags byte 0x12 match a mask of 0x02 tested for nonzero? What does that show?

Yes, 0x12 & 0x02 = 0x02. SYN is set together with ACK; a SYN-present test cannot distinguish initial SYN from SYN-ACK.

## 10. Describe what -S, -X and -l do, and what none of them does.

Absolute TCP numbers, hex plus ASCII display, and line buffering respectively. None increases captured bytes or decodes encrypted application contents.

## 11. Why might an analyst choose numeric rendering while comparing two datasets?

Avoid lookup delays, changing names and ambiguity; preserve stable address/port presentation. Names are not identity verification.

## 12. A capture shows SYNs but no replies. Give two alternatives to concluding an attack and one validation step.

Asymmetric observation, capture loss/truncation, unavailable server, normal retry or filtering are possible. Compare both directions with a suitable capture point and authorized service/firewall logs.

Total 60 marks. Below 48: revisit the relevant chapters, then try the exam without the key. No Academy grading implied.

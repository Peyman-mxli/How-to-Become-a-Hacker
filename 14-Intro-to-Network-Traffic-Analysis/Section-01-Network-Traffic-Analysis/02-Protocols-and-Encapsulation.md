# Layered protocol reasoning

[Class index](README.md)

| OSI layer | TCP/IP conceptual area | Observable evidence |
|---|---|---|
| 7 Application | Application | DNS, HTTP, TLS metadata |
| 6 Presentation / 5 Session | Application | Encoding, encryption and session semantics, often not separately identifiable on wire |
| 4 Transport | Transport | TCP/UDP endpoints, sequence and flags for TCP |
| 3 Network | Internet | IPv4/IPv6 source, destination, TTL/hop limit |
| 2 Data Link | Link | MAC addresses, EtherType, sometimes VLAN tags |
| 1 Physical | Link | Signal medium; not direct payload content in ordinary PCAP |

A physical transmission encodes a link-layer frame; at the receiving stack, headers are interpreted and removed. An Ethernet frame generally carries an IP packet; ARP is a counterexample. IP can carry ICMP, TCP, UDP and more. TCP encapsulates application bytes; HTTP may run inside TLS over TCP, or HTTP/3 over QUIC/UDP. Thus neither port 443 nor UDP universally identifies a protocol.

TCP SYN starts a handshake; SYN-ACK acknowledges and offers its own sequence number; ACK acknowledges. TCP sequence numbers track bytes plus sequence space used by SYN/FIN. Stream reconstruction handles out-of-order segments but an incomplete capture can leave gaps. UDP datagrams have source/destination port, length and checksum; the application may implement reliability. An ordered TCP stream does not imply messages match packet boundaries.

| Service example | Common registered port | Caveat |
|---|---|---|
| DNS | 53 TCP/UDP | Encrypted variants differ |
| HTTP | 80 TCP | Can be configured otherwise |
| HTTPS | 443 TCP; HTTP/3 often UDP | Encryption limits payload visibility |
| SSH | 22 TCP | Authorized administration or unauthorized use depending on context |

Optional: open the fixture in Wireshark; expand Ethernet II, IPv4 and TCP on packet 1, noting their respective fields. Inspect the DNS query and see UDP rather than TCP. Validate against IANA and RFCs, not a guessed port label. If no dissector identifies a protocol, inspect structural evidence and do not force a classification.

References: [TCP RFC](https://www.rfc-editor.org/rfc/rfc9293), [UDP RFC](https://www.rfc-editor.org/rfc/rfc768), [IANA ports](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml).

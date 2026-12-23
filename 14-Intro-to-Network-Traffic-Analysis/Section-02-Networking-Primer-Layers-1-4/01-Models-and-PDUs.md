# Networking models and protocol data units

[Class index](README.md)

## Models, services and peer relationships

The seven-layer OSI reference describes separate responsibilities, not seven mandatory software processes. TCP/IP is a protocol suite described here as four layers (some educational models distinguish five). Upper application/session/presentation tasks map to application; OSI transport and network map to transport and Internet; link covers data link and physical. A protocol provides peer communication; a service is what one layer offers the layer above.

| Layer | Control information example | Analysis question |
|---|---|---|
| Physical | Signals, timing | Is a physical/link error suspected? Most PCAPs do not contain waveform data |
| Data Link | Source/destination MAC, EtherType, optional VLAN | Which local next hop? |
| Network | IP source/destination, TTL or Hop Limit, protocol | Which logical endpoints and path? |
| Transport | TCP/UDP ports, TCP sequence and flags | Which flow and state? |
| Application | DNS name or HTTP method when visible | What behavior is observable? |

## Encapsulation walkthrough

A fictional 40-byte HTTP message becomes 60 bytes after a minimal 20-byte TCP header, 80 bytes after a minimal 20-byte IPv4 header, and 94 bytes after a 14-byte Ethernet header (excluding FCS, tags, padding or preamble). These numbers are illustrative and change with options. On wire an FCS may add four bytes; frame metadata in a capture is not transmitted as a header. At the receiver the layer parses its own fields and passes appropriate content upward. A TCP application receives bytes, not necessarily one PDU/message.

The equivalent IPv6 base header is 40 bytes; extension headers add more. Wireshark Packet Details proceeds from frame metadata through Ethernet, IP, TCP/UDP and decoded application fields. Expand headers and click fields to see corresponding byte ranges; encrypted payload may remain opaque.

Optional: open generated fixture; inspect one frame and identify byte ranges for Ethernet (14), IPv4 (20), TCP including options if present, and payload. Compare IPv6 UDP record. If lengths differ, inspect header-size fields, link type and capture snapshot length; do not force assumptions.

References: [IBM OSI model](https://www.ibm.com/think/topics/osi-model), [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122), [Wireshark User Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

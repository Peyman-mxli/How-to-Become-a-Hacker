# Section 08 — Tcpdump Packet Filtering

[Module index](README.md) | [Expanded classroom](Section-08-Tcpdump-Packet-Filtering/README.md) | [Section 07](07-Fundamentals-Lab.md)

## Objectives

Narrow captures and offline analysis by addresses, direction, network, protocol, port ranges, size, Boolean logic and TCP header flags. Understand capture-time loss versus reversible post-capture selection, numeric versus resolved output, absolute TCP numbering, ASCII and hex presentation, and buffered shell pipelines.

## Key concepts

| Need | Technique |
|---|---|
| One endpoint or prefix | Match an address or CIDR network; qualify direction when needed |
| Transport or application candidate | Select protocol and port/range, then corroborate the service |
| Size selection | Use inclusive less/greater or explicit strict comparisons |
| Multiple conditions | AND, inclusive OR and NOT; quote and group expressions |
| TCP connection initiation | Mask SYN bit; distinguish SYN and SYN-ACK |
| Evidence preservation | Keep original PCAP and apply repeatable offline filters |
| Search plaintext | Decode output, then use literal text matching; no reassembly/decryption guarantee |

Important corrections: use `dst`, not `dest`; IP protocol numbers are not transport-header offsets; `less` and `greater` include equality; port alone does not prove application; `-v/-X/-e` affect presentation, not capture length; lower-case `-l` buffers output by line; TCP sequence fields are 32-bit; offset 13 is the fourteenth TCP byte and SYN mask matches SYN-ACK too. RFC 9293 supersedes the original TCP RFC 793. IPv4 RFC 791, ICMP RFC 792 and UDP RFC 768 remain historical foundational references.

## Assessment and progress

Three conceptual questions (120 available question XP; 20 available section XP); answers verified against authoritative manual semantics and supplied privately. Acceptance/earned XP not yet evidenced. Section 7 practical remains pending. No separate mandatory live task identified in Section 8.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)

# Section 08 classroom — Tcpdump Packet Filtering

[Module index](../README.md) | [Core lesson](../08-Tcpdump-Packet-Filtering.md)

Original independent English course. Free offline practice; only use captures you own or are authorized to analyze.

1. [Filter architecture and evidence preservation](01-Filter-Architecture-and-Workflow.md)
2. [Hosts, networks and direction](02-Hosts-Networks-and-Direction.md)
3. [Protocol selection, transport ports and ranges](03-Protocols-Ports-and-Ranges.md)
4. [Packet-length filters and capture limits](04-Length-Filters-and-Capture-Limits.md)
5. [Boolean logic and safe expression grouping](05-Boolean-Logic-and-Grouping.md)
6. [Output formatting, name resolution and pipelines](06-Output-Formatting-and-Text-Pipelines.md)
7. [TCP flags and bitmask fundamentals](07-TCP-Header-Flags-and-Bitmasks.md)
8. [Repeatable defensive investigation and validation](08-Investigation-and-Validation.md)

## Resources

- [Command reference](Command-Reference.md)
- [Eight-panel filter atlas](Packet-Filtering-Atlas.svg)
- [Offline interactive classroom](Packet-Filtering-Interactive.html)
- [Worked examples by topic](Extra-Examples/README.md)
- [Original review exam](Review-and-Exam/Exam.md)
- [Explained answers and marking](Review-and-Exam/Answer-Key.md)
- [Deep dives](Deep-Dives/README.md)
- [Reusable Section 7 fixture generator](../Section-07-Fundamentals-Lab/generate_mixed_pcap.py)
- [Independent fixture verifier](../Section-07-Fundamentals-Lab/verify_mixed_pcap.py)

![Eight filter concepts](Packet-Filtering-Atlas.svg)

Generate the original mixed fixture in a disposable private directory as described in the [previous classroom](../Section-07-Fundamentals-Lab/README.md). The current lesson has three concept questions and no separate mandatory live lab in the supplied text. Exact Academy responses stay private. The practice below is optional and does not imply platform completion.

## References

- [Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)
- [libpcap filter language](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [IANA protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)
- [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)

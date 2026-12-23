# Technical deep dive — Why pipes, port qualifiers and protocol negation differ

[Classroom](../../README.md) | [Tcpdump documentation](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) | [BPF documentation](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)

TCP and UDP have numeric port fields; ICMP uses type/code and, for echo, identifier and sequence. An undirected BPF port predicate checks either source or destination of applicable transport packets. A directional predicate tests only its named direction. Protocol negation selects records outside the specified match, not necessarily only one other protocol. IPv4 ICMP and ICMPv6 have separate predicates. A shell pipeline is not a BPF expression. Line buffering changes delivery timing of decoded stdout into downstream tools. A text regex does not understand packet fields, so matching a number in a summary is weaker than matching the port explicitly.

**Check:** Given 2 server-to-client and 3 client-to-server fixture TCP records on server port 8080, verify the either/directional counts (5/2/3) with the independent parser and actual analyzer where available. Explain why no text search can reconstruct omitted packet bytes.

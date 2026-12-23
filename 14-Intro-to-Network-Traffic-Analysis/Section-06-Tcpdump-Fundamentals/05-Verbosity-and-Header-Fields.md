# Verbosity, IPv4 fields and checksum offload

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## Detail levels
Use -v, -vv, -vvv to progressively request dissector detail; availability depends on protocol and build. -q is concise. In an IPv4 verbose line, tos describes service/ECN bits; TTL limits hops; identification/offset/DF/MF concern fragmentation; protocol 6 is TCP, 17 UDP; IP length includes IP header and payload. Ethernet frame length differs. A displayed TCP length is application payload. Options include MSS, SACK permitted, timestamps and window scaling; actual receive window interpretation can require the SYN negotiation. TCP window 501 is the header field, not necessarily effective scaled window.

## Checksum caveat
A locally captured outbound packet may appear to have an invalid TCP/UDP checksum because the NIC fills it after the capture point. Validate with an independent observation point or host offload settings; do not presume attack or corruption. -K suppresses checksum verification, not the underlying issue. Do not change network settings just to learn this lesson.

## Optional exercise
Run `tcpdump -nnvXX -r training.pcap -c 1`. Compare IP total length with captured frame size including Ethernet bytes and inspect flags/checksum. Then run -q and observe formatting changes. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [Wireshark checksum guidance](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvChecksums.html)

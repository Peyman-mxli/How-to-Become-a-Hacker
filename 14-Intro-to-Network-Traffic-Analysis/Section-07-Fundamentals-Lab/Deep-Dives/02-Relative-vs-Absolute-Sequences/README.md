# Technical deep dive — Understanding TCP sequence numbers in detail

[Classroom](../../README.md) | [Tcpdump documentation](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) | [BPF documentation](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)

A TCP segment carries 32-bit sequence and acknowledgment fields. The first data byte following a SYN uses the initial sequence plus one. Acknowledgment identifies the next expected byte. FIN also consumes one sequence position. In the fixture the client starts 100000 and the responder starts 900000; data HELLO uses seq 100001 through 100005; responder ACK is 100006. In relative presentation the equivalent data range can be 1:6, peer ACK 6, after a reference is established. A capture beginning midstream can show a first absolute value even in normal relative mode; small numbers alone are not proof of mode. Compare normal and absolute output on the same saved fixture.

**Check:** For sequence 4294967294 and 4 data bytes, next sequence wraps to 2. This is sequence arithmetic, not a new TCP message or a count of frames. ICMP echo sequence does not use TCP acknowledgment semantics.

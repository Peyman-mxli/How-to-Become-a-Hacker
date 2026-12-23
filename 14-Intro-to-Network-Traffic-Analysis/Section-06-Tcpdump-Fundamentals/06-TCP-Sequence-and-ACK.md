# TCP sequence, acknowledgment and role inference

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## Numbers
A TCP sequence field is unsigned 32-bit (0 through 4294967295). A SYN or FIN consumes one sequence position even when payload length is zero. ACK means next byte expected from the peer; data of length N from sequence S spans [S,S+N) modulo 2^32. tcpdump normally shows relative numbers after it establishes a reference; the first observed sequence may be absolute. -S prints absolute sequence values. Small numbers alone are not proof of relative mode; check sequence progression and command context.

## Example
Synthetic client initial sequence 100000 sends SYN; server initial 900000 replies SYN/ACK acknowledging 100001; client ACKs 900001. Client sends five bytes starting 100001, server ACKs 100006. In relative display, payload can appear as 1:6, ack 6. A server is commonly the endpoint that responds to connection establishment and offers a service; source port or IP alone is not sufficient evidence. Examine SYN versus SYN/ACK and known topology.

## Optional exercise
Read fixture with `tcpdump -nn -r training.pcap` and `tcpdump -nnS -r training.pcap`. Locate client/server roles and data byte range; compare with generated packet bytes. If capture begins midway, record uncertainty. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)

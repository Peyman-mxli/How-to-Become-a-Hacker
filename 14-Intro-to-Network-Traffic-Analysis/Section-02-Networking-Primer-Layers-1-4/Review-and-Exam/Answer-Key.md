# Explained model answers — Networking Primer — Layers 1–4

[Practice exam](Exam.md) | [Classroom](../README.md)

Each numbered answer explains the reasoning, rather than merely naming a term. Equivalent technically sound language is acceptable. Questions and model answers are original, with fictional scenarios; they are not restricted HTB questions.

## 1. Name the data unit at Ethernet, IP and TCP levels, and describe nesting.

**Model answer:** Ethernet frame encapsulates an IP packet; the IP payload may contain a TCP segment. A segment may carry application data. Names help explain which headers a device interprets.

## 2. A source sends traffic beyond its subnet. Does the local Ethernet destination MAC normally belong to the final remote host?

**Model answer:** No. It normally identifies the next hop/default gateway on that link. Routing changes the link-layer frame along the path; destination IP normally stays the same unless translated.

## 3. Compute usable host range and broadcast for 192.0.2.64/26.

**Model answer:** /26 leaves six host bits, 64 addresses. Network .64, broadcast .127, traditional host range .65–.126 (62 addresses). Special prefix types have different conventions.

## 4. Compress 2001:0db8:0000:0000:0000:0000:0000:0021.

**Model answer:** 2001:db8::21. Remove leading zeros per hextet and compress one contiguous zero run. Never use two double-colons in one address.

## 5. For a 1500-byte IPv4 packet with 20-byte IP and 20-byte TCP headers, how many payload bytes remain?

**Model answer:** 1460 bytes assuming no options and standard headers. MTU is IP packet size here, not Ethernet-frame size. Additional options reduce available payload.

## 6. A client sends 12 bytes from absolute TCP sequence 7001. What ACK indicates all bytes received?

**Model answer:** 7013, since acknowledgment indicates the next expected byte. No SYN or FIN is part of this data segment.

## 7. Why cannot a router be relied on to fragment an IPv6 packet as it might for IPv4?

**Model answer:** IPv6 fragmentation is performed by the source, using the fragmentation extension header where needed. Routers forward or signal packet-too-big conditions; path MTU matters.

## 8. A UDP datagram is lost. Does UDP retransmit it automatically? How can an application recover?

**Model answer:** No built-in delivery or retransmission guarantee. An application can implement acknowledgments, timeout/retry or use a reliable transport; avoid guessing application logic from UDP alone.

## References

- https://www.rfc-editor.org/rfc/rfc9293
- https://www.rfc-editor.org/rfc/rfc8200

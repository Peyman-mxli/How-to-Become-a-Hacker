# Length, fragmentation and observation limits

[Deep dives](../README.md)

A classic PCAP record stores captured length and original reported length. Snap length limits what is retained, so captured length can be smaller than original. The stored Ethernet frame may omit CRC and padding; cooked Linux capture and loopback have different link representations. With 14-byte Ethernet, 20-byte IPv4 and 20-byte TCP headers, the no-payload synthetic record is 54 bytes. IPv4 options extend the IP header; TCP options extend TCP header; VLAN tags add bytes. IPv4 fragments after the first may lack transport ports, and some IPv6 extension chains complicate fixed offsets. Hardware offloads can present aggregated frames or apparently invalid outbound checksums. Use metadata and complete captures from an appropriate observation point. Never equate an isolated large packet with a complete file or a missing response with definitive packet loss.

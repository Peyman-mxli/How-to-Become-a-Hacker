# Optional original offline lab

[Class index](README.md)

The Python fixture generator writes a classic Ethernet PCAP without transmitting any packet or opening sockets. Documentation addresses only. Records intentionally combine synthetic observations from two Ethernet hops without interface metadata; this does not represent a real simultaneous capture. A complete simplified TCP exchange is followed by two copies of a fictional routed IPv4 UDP packet and an IPv6 DNS request/response. No private traffic.

1. Download `make-layers-fixture.py` into an empty practice folder. Check `python3 --version` or Windows `py -3 --version`. Run `python3 make-layers-fixture.py layers-demo.pcap` (Windows `py -3 make-layers-fixture.py layers-demo.pcap`). The file is created exclusively; existing output is not overwritten.
2. Record hash with `sha256sum layers-demo.pcap` or PowerShell `Get-FileHash -Algorithm SHA256 .\layers-demo.pcap`. A digest supports integrity after acquisition, not proof of source authenticity.
3. Open in Wireshark or use `tcpdump -nn -r layers-demo.pcap`. Expected 15 frames: 11 TCP, two synthetic IPv4 UDP hop observations and two IPv6 UDP DNS frames.
4. Filter `tcp`. Find three opening segments, a GET/response with pure ACKs, and a four-segment close. Verify handshake using `tcp.flags.syn == 1` (two frames); identify two FINs with `tcp.flags.fin == 1`. Compare raw sequence arithmetic to the lifecycle guide. Both SYN and FIN consume one position; ACK alone does not.
5. Filter `ip && udp`; expect two frames (same logical datagram at different links) with identical IPv4 endpoints and UDP payload, distinct Ethernet source/destination and TTL=64 then 63. Do not count them as separate application transactions without vantage metadata.
6. Filter `ipv6 && udp`; expect two frames, query and response with one common transaction ID. DNS response contains illustrative A record only; transport uses IPv6 independently of the DNS record type. Verify source/destination and hop limit.
7. Rehash to confirm the file is unchanged. Optional cleanup: delete only this generated file with `rm -- layers-demo.pcap` or `Remove-Item -LiteralPath .\layers-demo.pcap`, after confirming path. No live capture or network configuration changes.

Troubleshooting: check directory, permissions, capture format, and correct display versus BPF filters; if TShark unavailable use GUI or the interactive simulation. Check `tcp.seq_raw` versus `tcp.seq`; ACK field not meaningful when flag absent. Do not install anything merely to finish this theory lesson.

### Self-checks (original, not HTB)

Which fields change across a normal Ethernet routing hop? Frame MACs and IP TTL/hop limit, and IPv4 header checksum. Which remains unless translation/tunneling intervenes? Logical IP endpoints. Why can a UDP DNS query receive a response despite no UDP ACK? Application protocol provides response. Why can graceful close take three or four segments? FIN acknowledgement may be combined or separate. Why are IPv6 DNS records not necessarily AAAA? Transport IP version and queried DNS RR type are separate.

Assistant-side Python syntax and two deterministic runs passed: 15 frames, 1353 bytes; independent binary parser verified IPv4/IPv6, UDP/TCP checksums, opening/closing flags and sequence/ACK arithmetic, routed TTL and MAC changes, DNS query/answer and overwrite refusal. SHA-256: `7711a6b42d7142021874a91772985bcff39709c030f29487469f0bf36c5b2cf4`. No analyzer run or learner-side lab execution; all packet interpretation examples are synthetic.

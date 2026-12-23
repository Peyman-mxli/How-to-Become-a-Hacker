# Optional offline packet lab

[Class index](README.md)

This lab is optional, original and isolated. The generator constructs a classic Ethernet-format PCAP using Python standard library; it sends no packets and opens no sockets. All IPv4 endpoints use RFC 5737 documentation addresses. A small fixture models a handshake, HTTP request/response, DNS query and several initial SYNs to different destination ports. It contains no actual user data, credentials, exploit or live target.

## Steps

1. Obtain `make-fixture.py` and keep it in an empty practice folder. Check `python3 --version` (or Windows `py -3 --version`). Run `python3 make-fixture.py nta-demo.pcap` (Windows `py -3 make-fixture.py nta-demo.pcap`). Output: number of records and byte size. The script refuses to overwrite existing files.
2. Calculate initial evidence hash: `sha256sum nta-demo.pcap` or PowerShell `Get-FileHash -Algorithm SHA256 .\nta-demo.pcap`. Store hash with collection notes; this does not prove origin or completeness.
3. Open the PCAP in Wireshark or use `tcpdump -nn -r nta-demo.pcap`. Inspect packet ordering, protocol and endpoints. Expect nine packets: eight TCP and one UDP DNS.
4. Use `tshark -n -r nta-demo.pcap -Y 'tcp.flags.syn == 1 && tcp.flags.ack == 0' -T fields -e ip.src -e tcp.dstport`. Expect four initial SYNs; ports 80, 8080, 8443 and 9000. Compare with the single SYN-ACK and pure ACK on port 80. This is an artificial example, not an observed scan.
5. In Wireshark, display `dns`. Expected query name `demo.example`; no DNS response in fixture. Inspect UDP header. Display `http`; the illustrative GET /health and response may decode depending on dissector/reassembly settings.
6. Explain which packets would be discarded from a hypothetical live capture filtered by `tcp port 80`. Compare offline `tcpdump -nn -r nta-demo.pcap 'tcp port 80'` (five frames) and display `tcp.port == 80` in Wireshark. Original capture stays intact.
7. Recompute hash to confirm open/read operations have not changed it. Keep it private or delete only the generated file with `rm -- nta-demo.pcap` in Linux or `Remove-Item -LiteralPath .\nta-demo.pcap` in PowerShell, only once scope/path confirmed.

## Troubleshooting

Use the same working directory as the generator output; do not confuse shell quoting with filter syntax. If `tshark` is absent, use Wireshark or the browser companion instead. No root or capture privileges are required for offline files you can read. Do not substitute a real network capture.

## Self-check

1. Which evidence suggests an established connection? SYN, SYN-ACK, ACK and subsequent traffic; missing packets limit certainty.
2. What does one UDP DNS query prove? A query record exists, not that resolution succeeded.
3. Does display filtering discard the original data? No.
4. Why could the same SYN pattern be benign? Approved scanning or service trouble, and this fixture explicitly synthesizes it.
5. Which tool provides GUI dissection? Wireshark.

Verification: expected values are derived from the generator. Assistant-side Python 3 generation was syntax-checked and run twice: nine frames, 792 bytes; independent standard-library parsing verified headers, checksums, packet counts, SYN destination ports, example HTTP/DNS content, deterministic output and overwrite refusal. SHA-256 of the generated fixture: `9436f261d6baf431027218730282a9860d42a00780a2e4190d5d69e6d3c24188`. No actual tcpdump, TShark, Wireshark, ngrep or tcpick run; learner has not executed this optional lab.

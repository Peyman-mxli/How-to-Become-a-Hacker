# Section 06 classroom — Tcpdump Fundamentals

[Module index](../README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

Original, English-only optional learning resources; no real network traffic or assessment data.

1. [Installation, capture architecture and privilege](01-Installation-and-Architecture.md)
2. [Interfaces, bounded capture and filtering](02-Interfaces-and-Capture-Options.md)
3. [Name resolution and packet summaries](03-Numeric-Names-and-Protocol-Output.md)
4. [Link-layer headers and byte inspection](04-Ethernet-and-Hex-ASCII.md)
5. [Verbosity, IPv4 fields and checksum offload](05-Verbosity-and-Header-Fields.md)
6. [TCP sequence, acknowledgment and role inference](06-TCP-Sequence-and-ACK.md)
7. [Capture files, limits and evidence integrity](07-PCAP-Input-Output-and-Storage.md)
8. [Operational workflow and independent lab](08-Operational-Triage-and-Lab.md)

## Resources

- [Command reference](Command-Reference.md)
- [Eight-panel visual atlas](Tcpdump-Fundamentals-Atlas.svg)
- [Offline interactive classroom](Tcpdump-Fundamentals-Interactive.html) — download raw HTML and open locally
- [Synthetic PCAP generator](generate_training_pcap.py)

![Tcpdump fundamentals](Tcpdump-Fundamentals-Atlas.svg)

## Optional independent lab

Download the generator to a new private folder. Run `python3 generate_training_pcap.py training.pcap` in WSL. Python standard library only, no packet transmission. Then run `tcpdump -nn -r training.pcap`, `tcpdump -nnS -r training.pcap`, `tcpdump -nnvXX -r training.pcap`, and `tcpdump -nn -c 2 -r training.pcap`. Expected five Ethernet/IPv4/TCP frames: client SYN, server SYN-ACK, client ACK, five bytes HELLO, server ACK. Addresses are documentation-only. Absolute numbers 100000/900000; final ACK 100006. Fixture has no ongoing connection teardown or UDP. Compare expected vs observed on your installation. `sha256sum training.pcap` records file digest; delete only the generated file when finished. The generator refuses overwrite.

## Additional worked practice and assessment

- [Worked examples, in separate topic folders](Extra-Examples/README.md)
- [Original practice exam](Review-and-Exam/Exam.md)
- [Explained model answers and reasoning](Review-and-Exam/Answer-Key.md)

Optional, original material; no HTB XP or platform completion is implied.

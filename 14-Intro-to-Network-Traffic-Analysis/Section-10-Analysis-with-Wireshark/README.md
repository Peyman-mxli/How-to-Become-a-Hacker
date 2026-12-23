# Section 10 classroom — Analysis with Wireshark

[Module index](../README.md) | [Core lesson](../10-Analysis-with-Wireshark.md) | [Prior classroom](../Section-09-Interrogating-Network-Traffic/README.md)

Independent English-only learning resources. No live capture, root-running GUI, paid software, unauthorized inspection or private assessment answers required.

1. [Wireshark architecture, platforms and scope](01-Architecture-Platforms-and-Scope.md)
2. [Installation and platform verification](02-Installation-and-Verification.md)
3. [TShark switches, capture and output](03-TShark-Interfaces-Capture-and-Output.md)
4. [Termshark and tool selection](04-Termshark-and-Tool-Selection.md)
5. [The three Wireshark panes and data representation](05-Three-Panes-and-Packet-Dissection.md)
6. [GUI capture lifecycle and evidence retention](06-GUI-Capture-Save-and-Large-Files.md)
7. [Capture filters: BPF syntax](07-Capture-Filters-BPF.md)
8. [Display filters, comparisons and investigation](08-Display-Filters-and-Interpretation.md)

## Resources

- [Command reference](Command-Reference.md)
- [Eight-panel visual atlas](Wireshark-Analysis-Atlas.svg)
- [Offline interactive classroom](Wireshark-Analysis-Interactive.html)
- [Worked examples in separate folders](Extra-Examples/README.md)
- [Practice exam](Review-and-Exam/Exam.md)
- [Explained model answers](Review-and-Exam/Answer-Key.md)
- [Technical deep dives](Deep-Dives/README.md)
- [Section 9 original PCAP generator](../Section-09-Interrogating-Network-Traffic/generate_training_pcap.py)
- [Section 9 independent PCAP verifier](../Section-09-Interrogating-Network-Traffic/verify_training_pcap.py)
- [Original teaching PCAPNG converter](convert_fixture_to_pcapng.py)
- [Independent PCAPNG verifier](verify_pcapng_fixture.py)

![Wireshark structure and filters](Wireshark-Analysis-Atlas.svg)

The optional Section 9 training fixture is 17 fictional records: six DNS and 11 TCP, including an aborted handshake, established flow and two HTTP request/response pairs. Generate it in a private directory and verify with its original companion parser. The optional teaching converter accepts only the companion complete little-endian microsecond Ethernet PCAP layout and writes minimal PCAPNG (no network I/O). The independent verifier checks exact timestamps and packet bytes. It is not a general forensic conversion tool; real captures can include extra metadata or multiple interfaces.

## References

- [Wireshark user's guide](https://www.wireshark.org/docs/wsug_html_chunked/)
- [System requirements](https://www.wireshark.org/docs/wsug_html_chunked/ChIntroPlatforms.html)
- [Windows installation](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallWinInstall.html)
- [Wireshark download](https://www.wireshark.org/download.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Dumpcap manual](https://www.wireshark.org/docs/man-pages/dumpcap.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Termshark upstream](https://github.com/gcla/termshark)

# Section 07 classroom — Fundamentals Lab

[Module index](../README.md) | [Core lesson](../07-Fundamentals-Lab.md)

Original English-only resources for authorized local training. Required learner lab is pending; optional classroom exercises are not claimed performed by the learner.

1. [Lab scope, permissions and preparation](01-Lab-Scope-and-Preparation.md)
2. [Capture interface selection and bounded observation](02-Interface-Selection-and-First-Capture.md)
3. [Switches, formatting and relative TCP values](03-Capture-Switches-and-Formatting.md)
4. [BPF protocol selection, ports and directional qualifiers](04-BPF-Protocol-Port-and-Direction.md)
5. [Shell pipes, buffering and searchable text](05-Pipelines-and-Buffering.md)
6. [Capture file creation, permissions and integrity](06-Write-PCAP-and-Integrity.md)
7. [Read, interpret and verify captured evidence](07-Read-PCAP-and-Validate.md)
8. [Incident triage, baselines and troubleshooting](08-Baseline-Workflow-and-Troubleshooting.md)

## Resources

- [Command reference](Command-Reference.md)
- [Eight-panel visual atlas](Fundamentals-Lab-Atlas.svg)
- [Offline interactive classroom](Fundamentals-Lab-Interactive.html)
- [Synthetic mixed-protocol PCAP generator](generate_mixed_pcap.py)
- [Independent fixture verifier](verify_mixed_pcap.py)
- [Lab evidence checklist](Lab-Evidence.md)

![Capture workflow](Fundamentals-Lab-Atlas.svg)

## Optional offline practice

Download the Python generator into a private directory. Run `python3 generate_mixed_pcap.py mixed.pcap` using Python 3.11+; no network I/O or third-party packages. The fictional fixture contains five TCP frames (port 8080 on the responder), two IPv4 ICMP echo frames, two UDP frames (port 9000 on the responder), and inert payloads HELLO/PING/PONG. Run `tcpdump -nn -r mixed.pcap` and the example BPFs in chapters 3–4. Expected total 9; TCP 5; UDP 2; ICMP 2. Run `python3 verify_mixed_pcap.py mixed.pcap` to validate the original fixture with an independent binary parser (not a BPF engine). Check SHA-256 before and after reading. If tool not installed use approved package installation or inspect the Python source; do not claim runtime results without running it. Remove generated disposable files only.

## Additional worked practice and assessment

- [Worked examples, in separate topic folders](Extra-Examples/README.md)
- [Original practice exam](Review-and-Exam/Exam.md)
- [Explained model answers and reasoning](Review-and-Exam/Answer-Key.md)
- [Technical deep dives](Deep-Dives/README.md)

Optional, original material; no HTB XP or platform completion is implied.

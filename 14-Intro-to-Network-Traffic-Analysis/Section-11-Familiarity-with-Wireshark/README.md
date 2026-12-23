# Section 11 classroom — Familiarity With Wireshark

[Module index](../README.md) | [Core lesson](../11-Familiarity-with-Wireshark.md) | [Previous classroom](../Section-10-Analysis-with-Wireshark/README.md)

Original English-only teaching. Complete the five required practical tasks in order with actual learner evidence. Optional exercises are separate; no license purchase, credential capture, external probes or security changes. Use your own authorized device and scope.

1. [Helpdesk investigation scope and evidence](01-Helpdesk-Scope-and-Evidence.md)
2. [Task 1 — validate installation and learn GUI menus](02-Task-01-Installation-and-GUI.md)
3. [Task 2 — choose the active interface](03-Task-02-Interface-and-Address.md)
4. [Task 3 — apply a bidirectional capture filter](04-Task-03-Host-Capture-Filter.md)
5. [Task 4 — generate ordinary traffic and save evidence](05-Task-04-Generate-Traffic-and-Save.md)
6. [Task 5 — conversations, protocols and cleartext](06-Task-05-Sessions-and-Protocols.md)
7. [Diagnose slow browsing without overclaiming](07-Performance-Triage-and-Limits.md)
8. [Lab report, repeatability and safe practice](08-Lab-Report-Repeatability-and-Samples.md)

## Resources

- [Command and display filter reference](Command-Reference.md)
- [Required lab evidence worksheet](Lab-Evidence.md)
- [Eight-panel visual atlas](Wireshark-Familiarity-Atlas.svg)
- [Offline interactive classroom](Wireshark-Familiarity-Interactive.html)
- [Worked examples](Extra-Examples/README.md)
- [Original practice exam](Review-and-Exam/Exam.md)
- [Explained model answers](Review-and-Exam/Answer-Key.md)
- [Technical deep dives](Deep-Dives/README.md)
- [Fictional timing dataset](training_timeline.csv)
- [Offline timing analyzer](analyze_timeline.py)
- [Section 9 original traffic generator](../Section-09-Interrogating-Network-Traffic/generate_training_pcap.py)
- [Section 9 fixture verifier](../Section-09-Interrogating-Network-Traffic/verify_training_pcap.py)
- [Section 10 teaching format converter](../Section-10-Analysis-with-Wireshark/convert_fixture_to_pcapng.py)

![Wireshark helpdesk workflow](Wireshark-Familiarity-Atlas.svg)

The fictional timestamp data and optional PCAP are independent teaching artifacts, not the learner's actual web capture. Python analyzer uses standard library only, no network I/O. Do not post real user captures to GitHub.

## References

- [Wireshark user guide: Capture menu](https://www.wireshark.org/docs/wsug_html_chunked/ChUseCaptureMenuSection.html)
- [Capture options and interface selection](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html)
- [Capture filter syntax](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html)
- [Display filter syntax](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Microsoft Get-NetIPConfiguration](https://learn.microsoft.com/powershell/module/nettcpip/get-netipconfiguration)
- [Microsoft WSL networking](https://learn.microsoft.com/windows/wsl/networking)
- [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293.html), [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [RFC 9114 HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)

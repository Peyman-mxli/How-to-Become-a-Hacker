# Lab report, repeatability and safe practice

[Classroom index](README.md)

Five required milestones: validate installed GUI and menus; choose actual adapter/host address; set capture filter and start; generate ordinary browsing traffic and stop/save; analyze sessions/protocols/plaintext. Record actual outputs with date/time, scope, tool version, file hash and selected evidence. The [worksheet](Lab-Evidence.md) is intentionally pending. Do not claim a lab success from conceptual answers or synthetic data. If browser upgrades all public pages to HTTPS, no plaintext from those visits is a valid observation; compare with a separate original training packet file.

The official [Wireshark Sample Captures](https://wiki.wireshark.org/SampleCaptures) collection contains many protocol and incident samples, including potentially malicious traffic. Treat unknown capture files as untrusted, keep software up to date and use authorized isolated offline analysis. Do not execute or extract embedded malware, import unknown secrets, upload confidential PCAPs or replay traffic. Choose benign protocol examples for beginner practice. Use the existing fictional Section 9 generator and Section 10 PCAPNG converter to practice without actual traffic. Optional HTTP localhost demonstration uses inert files and binds to loopback only. No need to perform optional examples in chat.

Report: original evidence ID/hash, capture scope/filter, first/last timestamps, number of observed streams and criteria, confirmed decoded protocols and limitations, cleartext example only if non-sensitive, performance signals and plausible alternatives, validation/next steps. Use a consistent time display and record if traffic is filtered. Clean up disposable generated files only; retain original as authorized. Do not publish real learner or employee packet payloads, private host details or unrelated browsing evidence.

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

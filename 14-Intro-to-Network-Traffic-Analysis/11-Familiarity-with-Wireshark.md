# Section 11 — Familiarity With Wireshark

[Module index](README.md) | [Expanded classroom](Section-11-Familiarity-with-Wireshark/README.md) | [Section 10](10-Analysis-with-Wireshark.md)

## Objectives

Practice the Wireshark GUI and bounded, authorized host-specific live capture while evaluating a hypothetical slow-browsing helpdesk report. Verify capture visibility, identify actual sessions and decoded protocols, distinguish plaintext from TLS/QUIC and avoid assuming a connection count establishes compromise.

| Required task | Evidence |
|---|---|
| 1 | Installed GUI/version, menu familiarization |
| 2 | Correct browser egress adapter and host address |
| 3 | Verified BPF host filter and capture started |
| 4 | Ordinary web browsing as authorized, stop and save |
| 5 | Actual conversations, decoded protocols and cleartext findings |

Do not promise modern public sites will serve unencrypted HTTP; upgrades, caching, DNS encryption, redirects and QUIC may alter traffic. Use only authorized browsing without personal data and apply the capture filter before starting. Multiple TCP connections, HTTP/2 streams or QUIC connections are different observations, not proof of malware. Preserve capture privately and corroborate timing.

Three embedded lab discussion questions explained privately as expected concepts; there are no separate graded questions or XP specified in supplied text. Actual learner execution not verified (0/5). Prior Section 7 and Section 9 practical milestones remain pending. Separate optional examples use original fictional evidence only.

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

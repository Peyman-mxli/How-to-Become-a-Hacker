# Task 4 — generate ordinary traffic and save evidence

[Classroom index](README.md)

Once the capture is confirmed running with the correct scope, open a fresh nonsensitive browser tab and visit the two ordinary public websites specified by the course. Do not sign in, submit personal information, change HTTPS settings, disable VPN/security features or probe services. For each page record navigation start and completion observation (with timezone). Current HTTPS-only behavior, redirects, cached content, certificate negotiation and H3 may vary: it is scientifically valid if no unencrypted HTTP is present. Do not try to force plaintext to a public site.

Watch for new packets, stop using the Capture > Stop action promptly after pages load or at the preset limit. Save as a fresh private `section11-web.pcapng` (or chosen format), preserving the capture's original data. Do not overwrite unrelated files. If no visible packets, check capture state, correct adapter, host address, IPv6, VPN and browser cache; do not expand capture scope beyond authorization.

```powershell
Get-Item .\section11-web.pcapng | Select-Object Name,Length
Get-FileHash .\section11-web.pcapng -Algorithm SHA256
```
Use actual path. File size/hash verifies a defined artifact, not packet count or correctness. Record status bar counts and capture stop time. Do not publish captures with private browsing or cookies. For local plaintext comparison (optional, separate from course URLs) use the previous Section 9 original synthetic cleartext PCAP and optional approved localhost service in Extra Examples. Synthetic fixture never substitutes for actual learner task evidence.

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

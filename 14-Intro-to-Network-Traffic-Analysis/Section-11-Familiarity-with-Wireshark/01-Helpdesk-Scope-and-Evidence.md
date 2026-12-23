# Helpdesk investigation scope and evidence

[Classroom index](README.md)

## Scenario and objectives
An employee reports slow web browsing and apparently many connections. The analyst is authorized to observe only that laptop and test the report. Start with a hypothesis, not a compromise verdict. Multiple TCP sessions and web resources are frequently expected. Measure DNS, transport establishment, TLS where applicable and application timing; inspect failures, retransmissions, packet loss and endpoint/browser logs. A short capture is a sample, not an enterprise baseline.

Use an owned/authorized device, approved observation point and a short bounded window. Never run a packet capture of unrelated persons or collect private passwords/cookies, personal browsing or account traffic. Close unrelated applications/pages as practical without disabling security policies; use a fresh, nonsensitive browser tab and ordinary public pages only. Document device and active adapter, addresses (keep private), capture scope, date/time zone, versions, filters and capture count. Store the original in a private directory, hash it, then work on views/derived exports. A valid filter is not assurance of complete visibility. This lesson's five required tasks are pending actual learner evidence; optional synthetic training is separate.

The original course proposes ordinary web browsing to pepsi.com and http://apache.org. Websites and browser policies can change. HTTPS upgrade/redirect, caching, proxies, HTTP/3 or encrypted DNS may alter observations. Do not weaken browser security, bypass TLS errors, force a downgrade or promise plaintext from those sites. If no plaintext exists, report that fact and use a local inert HTTP fixture for comparison.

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

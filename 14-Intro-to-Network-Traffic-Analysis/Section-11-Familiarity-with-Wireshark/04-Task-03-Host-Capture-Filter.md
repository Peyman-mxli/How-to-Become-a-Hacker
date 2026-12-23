# Task 3 — apply a bidirectional capture filter

[Classroom index](README.md)

Use the actual address assigned to the chosen interface. Example addresses are reserved for documentation:
```text
host 192.0.2.10
```
The BPF expression matches packets with that source or destination address where supported. For the intended IPv4-only subset, explicitly use `ip and host 192.0.2.10`. If both authorized IPv4 and a specific IPv6 address are required, use `(ip and host 192.0.2.10) or (ip6 and host 2001:db8::10)` with actual addresses substituted. A single IPv4 host expression does not include all IPv6 traffic from the same device; IPv6 temporary addresses can change. ARP may also match some unqualified host conditions depending on link/protocol semantics. The capture filter targets traffic using the address, not a process: unrelated background apps on the same host may still appear.

In Wireshark select Capture > Options (or welcome screen capture filter field), choose only authorized adapter, enter host filter and check its validation. Do not type Wireshark display syntax (`ip.addr == ...`) into the capture-filter field. Set a duration such as 30–60 seconds or packet bound if practical, choose new private capture file when required, then Start. Avoid capturing before confirming the filter. Rejected frames cannot be recovered from the saved file, so scope carefully. For review, a display filter can narrow retained frames further without deleting original bytes. Verify actual selected interface/filter and start status before generating traffic. Handle errors: wrong address/interface, parser error, missing capture permissions, stale VPN or multiple address families.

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

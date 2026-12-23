# Task 2 — choose the active interface

[Classroom index](README.md)

A laptop may have Ethernet, Wi-Fi, VPN, loopback, virtual adapters and IPv4/IPv6 simultaneously. Capture on the adapter where the browser traffic is visible. If browsing on Windows, choose native Windows Wi-Fi/Ethernet or VPN interface appropriate to scope; do not choose WSL eth0 merely because a course screenshot uses it. WSL2 defaults to NAT networking though mirrored mode exists; capture visibility and assigned addresses depend on current configuration. The Windows and guest network stacks may see different packets/address transformations. Do not modify WSL or VPN settings for this lesson.

```powershell
Get-NetIPConfiguration
Get-NetAdapter | Format-Table Name,Status,InterfaceDescription
```
The first shows local IPs, gateways and DNS for usable connected adapters; the second helps map names and status to Wireshark list. Multiple up adapters do not prove all are browser egress; choose interface according to routing and target scope. On Linux: `ip -brief address` and `ip route` are read-only. Hover over interface in Wireshark welcome screen for IPv4/IPv6 details and activity graph. Activity alone does not prove relevant browser traffic.

Capture point must be authorized. With VPN, physical adapter may primarily show encrypted tunnel outer traffic, while tunnel adapter may show inner flow. A host filter on the post-NAT address may not match pre-NAT packets. Keep private IP values out of public GitHub. Record the local address and actual adapter, and identify whether IPv4, IPv6 or both are in scope. Task 2 is verified only from actual interface/address evidence.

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

# Web Messaging Industrial Terminology

| Term | Full name | Function | Identifier | Defense | Example |
|---|---|---|---|---|---|
| HTTP | Hypertext Transfer Protocol | Request/response application protocol; HTTPS protects HTTP using TLS. | TCP 80 HTTP; TCP 443 HTTPS, UDP 443 often HTTP/3 | Use HTTPS, secure sessions and application authorization. | UniTrack API request. |
| CRLF | Carriage Return Line Feed | Two control characters CR (0x0D) LF (0x0A), used for line endings e.g. HTTP/1.1 header lines. | Text convention, no port | Validate header values; prevent injection; use framework parsers. | Inspect HTTP/1.1 formatting. |
| AJAX | Asynchronous JavaScript and XML | Browser technique for asynchronous requests, commonly JSON today, often fetch or XMLHttpRequest. | Uses HTTP(S); no separate port | Server-side authorization, CSRF controls, validate responses. | ProTrack-MX loads data without page reload. |
| ISAPI | Internet Server Application Programming Interface | Microsoft IIS native extension/filter API, not a network protocol. | Software API, no dedicated port | Prefer supported application architectures; maintain legacy extensions. | Legacy IIS application inventory. |
| URI | Uniform Resource Identifier | Syntax for identifying a resource, including names and locators. | Identifier syntax, no port itself | Parse using library; validate schemes/hosts in security-sensitive contexts. | urn:isbn:9780131103627. |
| URL | Uniform Resource Locator | URI identifying a resource through its location/access mechanism. | Identifier syntax; scheme may imply service port | Validate redirects and origins; HTTPS does not establish user authorization. | https://example.org/api/items. |
| NNTP | Network News Transfer Protocol | Distributes and retrieves Usenet newsgroup messages. | TCP 119; 563 implicit TLS | Use TLS and authorized access; niche service. | News reader. |
| SIP | Session Initiation Protocol | Signaling to establish, modify and terminate sessions; media often uses RTP. | UDP/TCP 5060; TCP 5061 commonly TLS | Protect signaling and media (e.g. TLS and SRTP); authenticate users. | IP phone call signaling. |
| VoIP | Voice over Internet Protocol | Technology for transporting voice over IP; not one protocol. | No single port; SIP/RTP often used | Strong credentials, secure media, segmentation and monitoring. | Help desk IP telephony. |
| SMS | Systems Management Server | Historical Microsoft endpoint management product; predecessor to Configuration Manager; not text messaging here. | Product, no single protocol port | Use supported management platforms and patch policy. | Legacy endpoint inventory. |
| MBSA | Microsoft Baseline Security Analyzer | Retired Microsoft patch and configuration assessment utility. | Software, no single port | Use supported update compliance and security baseline tools. | Windows baseline review. |
| SCADA | Supervisory Control and Data Acquisition | Industrial monitoring/control architecture involving supervisory software, HMIs, PLCs and field devices. | Architecture; no single port | Safety-first segmentation, asset inventory, approved passive monitoring; no unauthorized testing. | Water treatment monitoring conceptual. |

## Practical context

HTTP(S) carries application requests. AJAX via fetch or XMLHttpRequest can use JSON. URI identifies resource; URL is locator. CRLF bytes 0d 0a; Python repr('\r\n') displays escapes and b'\r\n'.hex() gives 0d0a. Parse URL with urllib.parse.urlsplit('https://example.org/api/items') to get scheme https, host example.org, path /api/items. Offline only, no web request. SIP signaling distinct from RTP media; secure signaling/media separately. SMS and MBSA historical Microsoft tools; consult supported baselines. SCADA controls physical processes; prioritize safety and authorized passive review, no live testing. [curl](https://curl.se/), [Python urllib.parse](https://docs.python.org/3/library/urllib.parse.html), [Microsoft MBSA guidance](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/mbsa-removal-and-guidance), [CISA ICS](https://www.cisa.gov/topics/industrial-control-systems). UniTrack and ProTrack-MX rely on HTTPS, roles and validated API input; no deployment changes.

## References

- https://www.iana.org/assignments/service-names-port-numbers
- https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml
- https://www.rfc-editor.org/rfc/rfc4251
- https://www.rfc-editor.org/rfc/rfc959
- https://www.rfc-editor.org/rfc/rfc5321
- https://www.rfc-editor.org/rfc/rfc9110
- https://www.rfc-editor.org/rfc/rfc7868
- https://www.rfc-editor.org/rfc/rfc9568
- https://www.rfc-editor.org/rfc/rfc8907
- https://www.rfc-editor.org/rfc/rfc7296
- https://www.rfc-editor.org/rfc/rfc2784
- https://www.rfc-editor.org/rfc/rfc9580
- https://www.rfc-editor.org/rfc/rfc3986
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/mbsa-removal-and-guidance
- https://www.rfc-editor.org/rfc/rfc8915
- https://www.rfc-editor.org/rfc/rfc3748
- https://www.rfc-editor.org/rfc/rfc3261
- https://www.rfc-editor.org/rfc/rfc4301
- https://www.rfc-editor.org/rfc/rfc2637
- https://www.rfc-editor.org/rfc/rfc5905
- https://www.rfc-editor.org/rfc/rfc5531
- https://www.wireshark.org/docs/dfref/

# Diagnostic analysis: collection and filtering

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## From symptom to cause
Collect a read-only copy of existing PCAP/PCAPNG and flow logs, then confirm source coverage, capture duration, truncation, packet loss and direction. Capture on the relevant authorized boundary or segment; switch-local communications may never cross an edge sensor. A flow record normally describes endpoints, volume and timing rather than recoverable packet payload.

## Filter layers
Capture filter example (BPF): `net 192.0.2.0/24 and tcp`. The net token matches the subnet, and requires both operands, tcp selects TCP. It omits UDP and may hide context. In a stored capture, display filter `ip.addr == 192.0.2.0/24 && (http || ftp || ftp-data)` selects IPv4 matches and detected protocols. Parentheses group alternatives; || means OR and && means AND. Port-only filtering can miss alternate ports or negotiated data connections. Preserve the original; filter a working view.

## Optional exercise
Open a previously generated synthetic PCAP from Section 3; compare all frames with the display filter `http` and then `http.request.method == "GET"`. Note counts and the original frame numbers; remove the filter to recover the full view. If no match, verify protocol decoding, encryption, capture boundaries and the input file. Never assume no match means no event.

[Official TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html) · [HTTP fields](https://www.wireshark.org/docs/dfref/h/http.html)

# Explained model answers and marking guide

[Exam](Exam.md) | [Classroom](../README.md)

Award partial credit for correct reasoning. Maximum 60; suggested independent review threshold 48 (80%), not an HTB requirement.

## Question 1

An Ethernet hierarchy lists 200 frames, 180 IP and 100 TCP. Explain the correct TCP share and why the rows cannot be summed.

50% of all frames (2 marks); IP/TCP are descendants of Ethernet so rows overlap (2); identify denominator explicitly (1).

## Question 2

A conversation exchanges 6000 + 4000 bytes over 5 seconds. Calculate total bytes and bit rate.

10000 bytes (2); 10000 × 8 / 5 = 16000 bit/s (2); distinguish bits and bytes (1).

## Question 3

Two TCP flows share the same IP pair but different source ports. Explain the difference between IPv4 and TCP conversation views.

IP pair can be aggregated (2); TCP separates by address/port tuple and connection lifetime (2); use TCP view for session-level evidence (1).

## Question 4

Explain why a red expert diagnostic is insufficient to establish a malicious incident.

Diagnostic is heuristic/potential anomaly (2); ordinary loss/offload/visibility alternative (2); corroborate with capture and host evidence (1).

## Question 5

Segments arrive offset 3 'def', offset 0 'abc', offset 0 'abc'. Reconstruct with reasoning.

abcdef (2); order by offset (2); identical duplicate ignored (1).

## Question 6

A capture contains payload offsets 0–3 and 6–8. Describe the evidence limitation.

Offsets 4–5 missing (2); cannot assume bytes (2); report gap and seek independent evidence (1).

## Question 7

An HTTP response contains headers and Content-Length: 2 followed by OK. Identify correct exported bytes and suitable validation.

Only OK (2), length 2 (1), hash/reference or hex 4f4b (2).

## Question 8

A colleague asserts TCP 443 means HTTP object bytes are readable. Critique.

Port does not prove protocol (1); TLS hides application data (2); compatible authorized secrets and sufficient capture needed (2).

## Question 9

Decode FTP PASV port octets 156 and 64; explain how to find the file flow.

156 × 256 + 64 = 40000 (2); match negotiated endpoint and separate TCP stream (2); confirm transfer direction (1).

## Question 10

A download command and successful completion reply appear, but data-channel packets are missing. What can you responsibly report?

Observed command and reply (2); file bytes unavailable/not verified (2); no claim of extraction or complete transfer from PCAP (1).

## Question 11

Explain why a TCP stream index cannot be cited as a globally unique connection identifier.

Index local to analyzer/capture (2); report tuple and time/frame references (2); include capture hash/version (1).

## Question 12

You recover a benign object's bytes. Explain a reproducible evidence record and a safety precaution.

Record source/hash, filter/stream, direction and object length/hash (3); avoid executing untrusted objects (1); distinguish evidence from inference (1).

Review weak topics using the corresponding chapter and deep dive.

## Official references

- [Wireshark Statistics menu](https://www.wireshark.org/docs/wsug_html_chunked/ChUseStatisticsMenuSection.html)
- [Protocol hierarchy](https://www.wireshark.org/docs/wsug_html_chunked/ChStatHierarchy.html)
- [Conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Analyze menu](https://www.wireshark.org/docs/wsug_html_chunked/ChUseAnalyzeMenuSection.html)
- [Expert information](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvExpert.html)
- [Follow streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Export objects](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html)
- [FTP dissector fields](https://www.wireshark.org/docs/dfref/f/ftp.html)
- [FTP control/data channels](https://wiki.wireshark.org/FTP)
- [TCP specification, RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
- [Wireshark reassembly](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvReassemblySection.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)

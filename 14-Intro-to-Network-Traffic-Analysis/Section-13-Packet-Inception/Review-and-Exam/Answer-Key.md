# Explained exam answers and rubric

[Exam](Exam.md) | [Classroom](../README.md)

Maximum 60, suggested independent review threshold 48 (80%). Credit sound equivalent reasoning.

## Question 1

Explain why an investigator hashes the original capture before analysis.

Hash identifies exact bytes (2); preserve original and work on copy (2); hash does not prove authenticity (1).

## Question 2

Compare a decoded HTTP filter with TCP port 80.

HTTP protocol decoding (2); port either direction including ACK (2); nonstandard port/other content caveat (1).

## Question 3

Why is a 200 status distinct from an ACK?

Application status vs transport acknowledgment (3); not proof all body bytes captured (2).

## Question 4

A file claims image/jpeg but the first eight bytes match PNG. What do you report?

Advertised type conflicts with signature (2); validate structure with safe tools (2); avoid trusting extension alone (1).

## Question 5

A packet-local search fails to find JFIF. Can JPEG be excluded?

No (1); marker may be split or not present in Exif JPEG (3); use reassembled object and safe validation (1).

## Question 6

Explain why saving an entire HTTP TCP stream with .jpg extension may not create a valid JPEG.

Includes headers and possibly requests/multiple messages (3); export reassembled HTTP object (2).

## Question 7

You recover a known 245-byte PNG; source expected 245 but hash differs. Explain.

Same length not proof same bytes (2); inspect correct object, integrity and capture reassembly (2); report mismatch (1).

## Question 8

Why does a local VPN capture not necessarily show traffic visible on a remote host interface?

Different observation point (2); RDP transport is not raw remote segment traffic (2); correct authorized interface needed (1).

## Question 9

Write a display filter for TCP packets from a fictional client 192.0.2.10.

ip.src == 192.0.2.10 && tcp (4); source not either endpoint (1).

## Question 10

A passive FTP response ends in 210,10. Compute port and identify next step.

210 × 256 + 10 = 53770 (3); correlate separate data connection with control command/direction (2).

## Question 11

A POST contains a fictional account label and 200 status. What can and cannot be inferred?

Label and application response observed (2); no proof authentication or human identity (2); independent corroboration (1).

## Question 12

Write a four-part evidence record for an extracted image and state why it cannot prove covert data alone.

Capture hash/source, frame/stream and scope, output bytes/hash/type, limitations (4); separate forensic proof required (1).

## References

- [Wireshark capture options](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html)
- [Wireshark display filter manual](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [Follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Export objects](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html)
- [FTP protocol and dynamic ports](https://wiki.wireshark.org/FTP)
- [JFIF format specification](https://www.w3.org/Graphics/JPEG/jfif.pdf)
- [PNG specification](https://www.w3.org/TR/png-3/)
- [HTTP semantics RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)
- [NIST incident response recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

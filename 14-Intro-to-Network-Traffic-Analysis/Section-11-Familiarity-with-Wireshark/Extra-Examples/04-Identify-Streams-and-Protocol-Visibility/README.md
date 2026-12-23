# Recognize streams and protocol evidence offline

[Examples index](../README.md)

Generate the previous original training.pcap via the Section 9 generator. Open in Wireshark; in Statistics > Conversations TCP tab, inspect client ports 51000 and 51001. The former SYN/SYN-ACK/RST attempt is aborted; latter SYN/SYN-ACK/ACK completes, with request/response data. Two tuples do not mean two completed sessions. Apply `http.request`, inspect GET /health and POST /report, then `dns`, inspect A/AAAA/CNAME. Clear filter to restore 17 records. The fixture intentionally contains no TLS/QUIC; compare conceptual visibility (TLS encrypts application contents), not imaginary encrypted packets. Historical real capture or approved local HTTPS service would be needed for real TLS decoding. No live traffic or credentials.

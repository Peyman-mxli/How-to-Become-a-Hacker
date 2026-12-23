# Explained model answers

[Exam](Exam.md) | [Classroom](../README.md)

Apply 5 marks each (3 core, 2 reasoning); accept equivalent technically justified answers.

## 1. What should you record before reading an authorized capture?

Source/path, digest, size, version, scope, capture time/timezone and permissions; work read-only.

## 2. Explain tcpdump -r and -nn, and why no sudo is normally required here.

-r reads a saved capture, -nn makes numeric endpoints; a readable file does not require capture privileges.

## 3. What do TCP/80 and UDP/53 establish and what do they not establish?

Transport and port candidates; they suggest HTTP and DNS but cannot prove application identity. Verify decoded protocol and direction.

## 4. A SYN on port 51000 receives SYN+ACK and then RST; another connection gets SYN, SYN+ACK, ACK. Which completes?

The second ordinary handshake. First aborted before final ACK. Check tuple, sequence numbers and timestamps.

## 5. Client SYN seq 456 and server SYN+ACK seq 900, ack 457: what must the final matching ACK acknowledge?

901; client's next sequence is 457, ignoring SYN data/options caveats; SYN consumes one sequence number.

## 6. Distinguish initial SYN timestamp versus established conversation timestamp.

First SYN marks observed attempt; final matching ACK marks observed ordinary completion. Record both with UTC/epoch and frame numbers.

## 7. How can we identify a DNS responding resolver from a capture?

Match query and response IDs, names, endpoints/ports/direction, response flag, timing. Resolver is not necessarily authoritative.

## 8. Explain A, AAAA and CNAME record differences.

A IPv4, AAAA IPv6, CNAME alias to canonical owner. Values are historical evidence; one name may have several answers.

## 9. Why might live DNS lookup produce a different historical address?

DNS answers/TTL, caching, geography, changes and time differ. Use captured responses for the actual analysis.

## 10. How can you count HTTP methods and response statuses, and what if two have equal frequencies?

Use decoded fields, count occurrences (e.g. sort/uniq -c), validate reassembly and multiple messages; state tie if equal.

## 11. What may the HTTP Server header prove?

It proves observed header text associated with response under parsing assumptions, not verified backend software/version, identity or vulnerability.

## 12. Why is BPF tcp port 80 different from display filter http.request?

BPF compares transport fields on individual packets; display filter uses decoded protocol fields/context. Port selection includes handshakes and ACKs; HTTP filter targets requests.

Below 48/60: revisit relevant chapters, then attempt without notes.

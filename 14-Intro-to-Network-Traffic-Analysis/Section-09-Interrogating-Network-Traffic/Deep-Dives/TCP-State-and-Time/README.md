# TCP establishment and timestamps

[Deep dives](../README.md)

In ordinary three-way establishment, the initiator sends SYN with sequence x, peer sends SYN+ACK with sequence y and acknowledgment x+1, initiator sends ACK with sequence x+1 and acknowledgment y+1 (modulo 2^32). SYN consumes one sequence number, as does FIN; data consumes sequence space by byte count. A reset before the final matching ACK means the ordinary handshake was aborted. The final ACK can carry data. TCP simultaneous open, retransmissions, duplicate records, capture loss and out-of-order viewing can require additional context. Don't infer success from an ACK bit in arbitrary packets. Inspect both directions and stream/timestamp. The training fixture includes one aborted attempt preceding a full ordinary handshake. Use packet number and epoch/UTC timestamp to distinguish attempts and established conversations. A packet timestamp describes observation at the capture point, not guaranteed remote processing time.

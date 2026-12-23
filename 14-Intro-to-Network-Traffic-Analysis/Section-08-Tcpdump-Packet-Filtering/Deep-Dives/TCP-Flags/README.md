# Bit-level TCP flag arithmetic

[Deep dives](../README.md)

The conventional flags byte is unsigned. Number bits from the right starting at zero.

| Flag | Binary mask | Hex |
|---|---|---|
| FIN | 00000001 | 0x01 |
| SYN | 00000010 | 0x02 |
| RST | 00000100 | 0x04 |
| PSH | 00001000 | 0x08 |
| ACK | 00010000 | 0x10 |
| URG | 00100000 | 0x20 |
| ECE | 01000000 | 0x40 |
| CWR | 10000000 | 0x80 |

For SYN-ACK, 00010010 AND 00000010 = 00000010. Equality to the mask proves SYN exists, not that all other flags are clear. To check SYN set and ACK clear, mask both bits (0x12) and compare the result to 0x02. Any SYN-or-FIN test uses a mask of 0x03 and a nonzero comparison. Header offset 13 is zero-based from TCP start, not Ethernet start; variable IP header lengths and extension chains matter. Prefer readable named masks; verify compiler support. Modern RFC 9293 is the base TCP reference. Do not use flags alone as a verdict about intent.

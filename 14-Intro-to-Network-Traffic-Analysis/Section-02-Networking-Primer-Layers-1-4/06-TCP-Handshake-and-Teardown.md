# TCP connection lifecycle and sequence arithmetic

[Class index](README.md)

## Establishment

A listener accepts incoming TCP connection requests on a local endpoint; a client uses an available source port and begins synchronization. Important flags: SYN synchronizes sequence space, ACK marks a valid acknowledgement field, FIN signals no more data from sender, RST indicates abrupt reset, PSH requests prompt handling of data where applicable. Flags are bits, not separate protocol messages.

| Direction | Flags | Raw sequence | Raw acknowledgement |
|---|---|---:|---:|
| Client to server | SYN | 1200 | not valid |
| Server to client | SYN ACK | 5000 | 1201 |
| Client to server | ACK | 1201 | 5001 |

Each SYN occupies one sequence position. Options are conveyed in TCP headers: MSS advertises maximum TCP segment data an endpoint accepts; window scale extends advertised window interpretation; SACK permitted enables selective acknowledgments if negotiated; not every option exists in every SYN. Values may be asymmetric. Window size in header is not equivalent to total send rate or congestion window.

## Data progression

For 40 bytes from client starting at sequence 1201, next expected is 1241. A server ACK=1241 acknowledges through byte 1240. Data and FIN can share segments. Pure ACK consumes zero sequence positions. Formula for in-order synthetic segments: next SEQ = (SEQ + payload byte length + SYN?1:0 + FIN?1:0) modulo 2^32. ACKs may be cumulative, delayed, duplicated or piggybacked; out-of-order segments and SACK complicate interpretation. Wireshark often displays numbers relative to first seen sequence.

## Graceful close and abort

A full-duplex connection closes each direction independently. Common sequence:
1. A sends FIN+ACK; A's FIN uses one position.
2. B acknowledges A's FIN.
3. B sends its own FIN+ACK.
4. A acknowledges B's FIN.

B can combine steps 2 and 3; this yields a three-segment close. A capture that misses the FIN or ACK does not establish that the close was abnormal. FIN is not RST; RST aborts. TIME-WAIT helps prevent delayed duplicates from contaminating a future connection. A half-closed connection can continue data in the other direction.

Optional filters in the saved capture: `tcp.flags.syn == 1`, `tcp.flags.syn == 1 && tcp.flags.ack == 0`, `tcp.flags.fin == 1`, `tcp.stream == 0` if the first stream is the intended flow (verify first). Select fields `tcp.seq_raw` and `tcp.ack_raw` rather than assuming display-relative values. Review [offline lab](08-Offline-Packet-Lab.md) and interactive view.

Reference: [RFC 9293 sections 3.4–3.6](https://www.rfc-editor.org/rfc/rfc9293), [Wireshark relative numbers](https://wiki.wireshark.org/tcp_relative_sequence_numbers).

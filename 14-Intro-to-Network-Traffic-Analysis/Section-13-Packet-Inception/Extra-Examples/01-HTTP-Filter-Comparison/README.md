# Compare port and protocol display scopes

[Examples](../README.md) | [Classroom](../../README.md)

Given a synthetic web session of 12 TCP frames including a handshake, ACKs and two HTTP messages, `tcp.port == 80` can match all 12 while `http` may show just the decoded message frames. These are illustrative counts, not a fixture prediction. Open image-demo/image-training.pcap, compare both actual filtered counts, and record whether reassembly means the complete response appears on a later segment. Clear filter before measuring total.

Record observations, scope, limitations and cleanup steps. Original optional material, no course answer sheet.

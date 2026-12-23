# Identify an RDP candidate from metadata

[Examples](../README.md) | [Classroom](../../README.md)

Fictional example: a TCP SYN from documentation client 192.0.2.10:55000 to 192.0.2.20:3389, followed by SYN-ACK and ACK; TLS recognized later. The client initiated TCP, the peer listens on a conventional port, and TLS is observed. This is not proof of account authentication. Use port and TLS filters, inspect stream and metadata, then report limitations. Do not assume actual training addresses.

Record expected versus actually observed evidence, limit scope and retain only non-secret notes.

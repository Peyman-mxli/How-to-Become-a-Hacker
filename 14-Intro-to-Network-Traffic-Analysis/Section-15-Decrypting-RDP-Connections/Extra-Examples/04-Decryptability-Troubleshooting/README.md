# Reason about missing handshake or secret

[Examples](../README.md) | [Classroom](../../README.md)

Given TLS 1.2 ECDHE_RSA and a matching certificate private key, RSA-only configuration cannot derive traffic encryption from it. An approved matching keylog may help if sufficient packet context. If trace lacks the needed handshake or is truncated, note why decryption may fail. Use only compatible authorized materials; do not change production to old suites. Preserve source and document lack of visibility.

Record expected versus actually observed evidence, limit scope and retain only non-secret notes.

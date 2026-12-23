# Explain key and certificate boundaries

[Examples](../README.md) | [Classroom](../../README.md)

A colleague has exported only a public certificate signed by a CA. Its public key and identity are visible, but private key absent. Even if a matching server private key is legitimately available, ECDHE traffic remains protected absent session secrets. Check certificate/key provenance and negotiated exchange. No extraction of third-party keys or weakening settings required. The local fixture generates its own ephemeral lab certificate and key.

Record expected versus actually observed evidence, limit scope and retain only non-secret notes.

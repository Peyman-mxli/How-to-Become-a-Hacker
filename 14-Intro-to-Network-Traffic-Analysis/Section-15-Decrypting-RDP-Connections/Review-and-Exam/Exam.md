# Original RDP/TLS decryption exam

[Classroom](../README.md) | [Explained answers](Answer-Key.md)

12 independent questions, five marks each (60 total), suggested 40 minutes. Original conceptual exam, not HTB assessment copy.

1. An empty rdp display filter accompanies TCP traffic on 3389. Explain what can be observed and what remains unknown.

2. A public X.509 certificate is received. Can a private key be extracted from the certificate alone? Explain.

3. A full TLS 1.2 handshake uses static RSA transport and matching server key exists. Is decryption guaranteed?

4. TLS 1.2 ECDHE_RSA uses RSA certificate. Why is its private key not sufficient?

5. Does TLS 1.3 support static RSA key transport? Explain implication.

6. What is forward secrecy and one limitation?

7. Why should handshake negotiation be inspected instead of only a TLS 1.3 record's legacy version?

8. You added a private key in Wireshark, but no decoded RDP appears. Give three legitimate checks.

9. Why might Follow TCP Stream show encrypted bytes even after TLS settings are configured?

10. A decrypted account label appears. Does it prove the human operator?

11. Explain handling of a generated training keylog and real incident keylog.

12. Write a concise evidence record for authorized TLS decryption.

# NTLM authentication flow and compatibility

[Lesson](../08-NTLM-Authentication.md)

## NTLM authentication flow

Connection-oriented NTLM uses three messages:
1. NEGOTIATE_MESSAGE: client advertises supported protocol features.
2. CHALLENGE_MESSAGE: server sends challenge and associated information.
3. AUTHENTICATE_MESSAGE: client returns authentication proof and relevant identity fields.

A member server can ask a DC to validate a domain account's response through Netlogon. A local account may be validated locally; the application server is not necessarily a DC. Authentication does not itself confer administrator rights. Password is not sent as plaintext in the NTLM exchange.

NTLMv1 uses an eight-byte server challenge and a 24-byte response in the original scheme; it uses legacy DES-based computation from LM or NT material. NTLMv2, historically introduced with NT 4.0 SP4 according to the course, uses NT-derived keys, HMAC-MD5 proofs and client/server challenge data plus timestamp and target information in the NTLMv2 response. LMv2 response is distinct from legacy LM password storage and is not invariably sent. Protocol version is policy-dependent; the presence of Negotiate does not imply that v1 and v2 are negotiated as interchangeable versions. NTLMv2 is stronger than v1 but does not eliminate relay or offline guessing risk. Captured challenge-response data is not directly interchangeable with a raw NT hash for pass-the-hash.

Modern update: Microsoft documents removal of NTLMv1 starting Windows 11 24H2 and Windows Server 2025. NTLMv2 remains available in Server 2025 but is deprecated. Legacy compatibility should be assessed on specific systems rather than assuming historical defaults remain true. Prefer Kerberos when appropriate; inventory fallback dependencies and test changes.

- [Microsoft NTLM message syntax](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-nlmp/907f519d-6217-45b1-b421-dca10fc8af0d)
- [NTLM connection-oriented flow](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-nlmp/1fbf5c3b-04c1-4591-a4be-9dc232c4744b)
- [NTLMv2 authentication](https://learn.microsoft.com/es-es/openspecs/windows_protocols/ms-nlmp/5e550938-91d4-459f-b67d-75d70009e3f3)
- [Kerberos public key initial authentication (PKINIT)](https://learn.microsoft.com/en-us/openspecs/windows_protocols/MS-PKCA/d0cf1763-3541-4008-a75f-a577fa5e8c5b)
- [Cached domain logon information](https://learn.microsoft.com/en-us/troubleshoot/windows-server/user-profiles-and-logon/cached-domain-logon-information)
- [Cached logon policy](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/interactive-logon-number-of-previous-logons-to-cache-in-case-domain-controller-is-not-available)
- [Windows 11 24H2 changes](https://learn.microsoft.com/en-us/windows/whats-new/whats-new-windows-11-version-24h2)
- [Windows Server removed/deprecated features](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server-2025)

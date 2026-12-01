# 08 — NTLM Authentication

Module 10 | Section 8/16 | December 1, 2026 | Three questions, 60 displayed XP; acceptance unverified.

[Module index](README.md) · [Hash distinctions](Guides/AD-Password-Material-Types.md) · [NTLM exchange](Guides/AD-NTLM-Authentication-Flow.md) · [Cached logon](Guides/AD-Cached-Domain-Logon.md) · [Policy reference](Tools/08-AD-Authentication-Policy-Inspection.md) · [Offline explorer](Assets/08-NTLM-Interactive.html)

Original independent notes from learner-supplied course. Supplemental technical distinctions and current version information identified separately.

![Original diagrams](Assets/08-NTLM-Foundations.svg)

## Stored credentials and protocol responses

LM (LAN Manager) and NT are historical password-derived stored values. NTLMv1/v2 are network challenge-response authentication protocols, not interchangeable names for the stored NT hash. Net-NTLMv1/v2 are common names for captured response formats, not the raw NT hash. DCC/MSCache verifies cached interactive domain logons. Kerberos is a ticket-based authentication protocol, not a password hashing algorithm. Conventional Kerberos uses symmetric cryptography; PKINIT enables public-key initial authentication. The course comparison table lists historical DES/MD5; modern Kerberos can use AES. NTLM does not inherently authenticate the server to the client in the same way Kerberos mutual authentication can.

| Material | Category | Key distinction |
|---|---|---|
| LM | Stored password-derived value | Legacy uppercase, 14-character limitation, split into two independent seven-byte portions |
| NT | Stored password-derived value | MD4 over UTF-16LE password, 16 bytes, unsalted |
| Net-NTLMv1 | Network response | Challenge-dependent, legacy DES-based response |
| Net-NTLMv2 | Network response | Challenge-dependent, HMAC-MD5-based proof using NT-derived key |
| DCC2 / MSCache2 | Cached local logon verifier | Not raw NT hash; iterative password-derived verifier |
| Kerberos | Authentication protocol | Tickets, session keys, optional public-key initial authentication |

The source traces LM to 1987 OS/2, legacy Windows stored both LM and NT values, and LM storage is disabled by default beginning Vista/Server 2008. Its uppercase conversion, padding, independent portions and DES-based design make it unsuitable for modern password protection. Full LM and NT stored values are 16 bytes, normally 32 hexadecimal characters; the lesson's short LM example represents only half of this length. NT hashes are not salted, as with LM, so identical passwords produce identical stored values. Unicode UTF-16LE is an encoding, not a fixed 65,536-character password alphabet. Historical cracking performance claims depend on hardware, candidate space and password quality; no benchmark independently established. No credential values, cracking commands, target addresses, or reproduction of the pass-the-hash example.

Typical historical export record shape (redacted, illustrative, not executable): ACCOUNT:RID:[LM VALUE]:[NT VALUE]::: . RID 500 identifies the built-in administrator account within its issuing authority, even if renamed. This is a tool export convention, not an NTLM network message or an AD schema record. LM placeholder presence does not establish stored LM credentials. SAM holds local account data; writable DCs store domain account data in NTDS.DIT. Protect both and associated backups.

## NTLM authentication flow

Connection-oriented NTLM uses three messages:
1. NEGOTIATE_MESSAGE: client advertises supported protocol features.
2. CHALLENGE_MESSAGE: server sends challenge and associated information.
3. AUTHENTICATE_MESSAGE: client returns authentication proof and relevant identity fields.

A member server can ask a DC to validate a domain account's response through Netlogon. A local account may be validated locally; the application server is not necessarily a DC. Authentication does not itself confer administrator rights. Password is not sent as plaintext in the NTLM exchange.

NTLMv1 uses an eight-byte server challenge and a 24-byte response in the original scheme; it uses legacy DES-based computation from LM or NT material. NTLMv2, historically introduced with NT 4.0 SP4 according to the course, uses NT-derived keys, HMAC-MD5 proofs and client/server challenge data plus timestamp and target information in the NTLMv2 response. LMv2 response is distinct from legacy LM password storage and is not invariably sent. Protocol version is policy-dependent; the presence of Negotiate does not imply that v1 and v2 are negotiated as interchangeable versions. NTLMv2 is stronger than v1 but does not eliminate relay or offline guessing risk. Captured challenge-response data is not directly interchangeable with a raw NT hash for pass-the-hash.

Modern update: Microsoft documents removal of NTLMv1 starting Windows 11 24H2 and Windows Server 2025. NTLMv2 remains available in Server 2025 but is deprecated. Legacy compatibility should be assessed on specific systems rather than assuming historical defaults remain true. Prefer Kerberos when appropriate; inventory fallback dependencies and test changes.

## Domain cached credentials

A disconnected domain-joined workstation may permit interactive sign-in for a previously authenticated user using local cached verification information. The typical Windows default is ten cached logons; policy is configurable, and historical exceptions exist. It refers to prior domain users, not a stack of ten password changes for one account. DCC1/DCC2 (MSCache) are cached password verifiers rather than NT hashes. DCC2 uses an iterative derivation; the course's sample format is redacted to $DCC2$10240#[ACCOUNT]#[VERIFIER]. Cached sign-in does not imply that services requiring live domain validation will work. DCC values are not directly usable for pass-the-hash. Offline guessing remains a risk, especially weak passwords. The course identifies the protected SECURITY hive cache; do not read or export cached secret data. Review the security policy Interactive logon: Number of previous logons to cache (in case domain controller is not available). Reducing caching has availability consequences for mobile/remote users. No policy changed.

## Defensive interpretation and optional read-only reference

Pass-the-hash refers to misuse of reusable NT credential material without knowing its password. Relay concerns forwarding an authentication exchange in an applicable context. Offline guessing tests candidates against stolen verification material. These are different risks, not interchangeable actions. Do not reproduce the supplied remote credential-use example or publish real hashes, users or addresses. Strong unique passwords, disabling legacy LM/NTLMv1 where supported, reducing NTLM dependencies, applicable SMB signing, extended protection, protected administrative identities, Credential Guard where supported, least privilege and endpoint monitoring reduce risk. Signing and channel binding apply to specific protocols; do not assume a single switch eliminates every relay risk. Plan and test compatibility before changing authentication policy.

Optional local policy metadata commands, not required or executed:
~~~powershell
Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name LmCompatibilityLevel -ErrorAction SilentlyContinue
Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon' -Name CachedLogonsCount -ErrorAction SilentlyContinue
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624,4625} -MaxEvents 10 |
    Select-Object TimeCreated,Id,ProviderName
~~~
Missing registry value is not proof of effective policy; defaults, domain policy and OS version matter. Event availability depends on auditing/permissions; event ID alone does not identify NTLM or compromise. No registry secret reads, extraction, login attempts, network scans or software installs.

## Application comparison

Hypothetical UniTrack/ProTrack-MX: keep credential verification separate from session authentication and authorization; prefer modern salted adaptive password hashing for application-managed passwords rather than legacy NT/LM. Never copy credential data into logs. No project changes.

## References

Microsoft sources retrieved December 1, 2026:
- [Microsoft NTLM message syntax](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-nlmp/907f519d-6217-45b1-b421-dca10fc8af0d)
- [NTLM connection-oriented flow](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-nlmp/1fbf5c3b-04c1-4591-a4be-9dc232c4744b)
- [NTLMv2 authentication](https://learn.microsoft.com/es-es/openspecs/windows_protocols/ms-nlmp/5e550938-91d4-459f-b67d-75d70009e3f3)
- [Kerberos public key initial authentication (PKINIT)](https://learn.microsoft.com/en-us/openspecs/windows_protocols/MS-PKCA/d0cf1763-3541-4008-a75f-a577fa5e8c5b)
- [Cached domain logon information](https://learn.microsoft.com/en-us/troubleshoot/windows-server/user-profiles-and-logon/cached-domain-logon-information)
- [Cached logon policy](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/interactive-logon-number-of-previous-logons-to-cache-in-case-domain-controller-is-not-available)
- [Windows 11 24H2 changes](https://learn.microsoft.com/en-us/windows/whats-new/whats-new-windows-11-version-24h2)
- [Windows Server removed/deprecated features](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server-2025)

## Questions and Answers

All three course answers supplied privately from lesson; acceptance and earned XP unverified. Independent review: Kerberos supports symmetric ticket cryptography and public-key initial authentication; connection-oriented NTLM uses negotiation, challenge and authentication proof; typical cached domain logon default is ten. Public record does not reproduce exact assessment prompts or secret-bearing examples because publication eligibility is not established. No practical task required. Next: submit and Mark Complete & Next, supply Section 9.

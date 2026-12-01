# Password material distinctions

[Lesson](../08-NTLM-Authentication.md)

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

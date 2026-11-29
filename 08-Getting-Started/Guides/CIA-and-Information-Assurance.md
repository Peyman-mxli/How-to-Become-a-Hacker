# CIA and information assurance

[Lesson](../01-Infosec-Overview.md) | [FIPS 199](https://csrc.nist.gov/pubs/fips/199/final)

CIA describes security objectives, not a single product. Classify physical and digital information, identify owners, map access and dependencies, assign appropriate controls and verify their effectiveness. Information assurance also concerns maintaining operations through incidents, natural disasters and malfunctions.

| Objective | Preventive control | Detective control | Corrective control |
| --- | --- | --- | --- |
| Confidentiality | MFA, least privilege, TLS | Access logs and anomaly alerts | Revoke exposed access, rotate secrets |
| Integrity | Authorization, constraints, signed releases | Trusted hash verification, audit trails | Restore known-good data |
| Availability | Redundancy, capacity limits | Health checks and alerting | Failover and tested restore |

Authentication asks who; authorization asks what actions are allowed. TLS encrypts data in transit but does not replace authorization. Encryption at rest cannot protect plaintext from a compromised authorized application. SHA-256 is an unkeyed digest, not encryption or a password storage scheme; use a purpose-built password hash such as scrypt/Argon2id with salt and suitable parameters. HMAC validates integrity/authenticity for parties sharing a secret; digital signatures can be verified using a public key. Protect trusted baselines and keys independently.

Local disposable-directory examples, no execution claimed: PowerShell `Get-FileHash -Path .\\integrity-demo.txt -Algorithm SHA256`; extract `.Hash`. Ubuntu `sha256sum integrity-demo.txt` computes digest, `sha256sum -c integrity-demo.sha256` checks a stored manifest. A mismatch can mean content, encoding or line ending changed; do not infer attacker identity. Full commands and expected output in lesson. If path not found check current folder (`Get-Location` or `pwd`); if mismatch, compare exact bytes with trusted baseline. No installation.

Availability planning: recovery time objective (RTO) is targeted recovery time; recovery point objective (RPO) is tolerable data loss measured in time. For example RTO 4 hours, RPO 1 hour are planning targets, not guarantees. Test restores in an isolated environment, document elapsed time and confirm records are consistent. Continuity keeps essential services functioning while disaster recovery restores systems.

UniTrack: verify authorized test user can read only permitted student records, verify access events cannot be changed without permissions, and validate backup restoration using synthetic records. ProTrack-MX: RLS and storage policies, authenticated updates, database constraints and recovery. No vulnerabilities asserted. See [offline simulator](../Assets/01-Infosec-Interactive.html).

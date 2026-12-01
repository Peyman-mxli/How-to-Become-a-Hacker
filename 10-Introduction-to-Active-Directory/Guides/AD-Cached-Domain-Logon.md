# Cached domain logon

[Lesson](../08-NTLM-Authentication.md)

## Domain cached credentials

A disconnected domain-joined workstation may permit interactive sign-in for a previously authenticated user using local cached verification information. The typical Windows default is ten cached logons; policy is configurable, and historical exceptions exist. It refers to prior domain users, not a stack of ten password changes for one account. DCC1/DCC2 (MSCache) are cached password verifiers rather than NT hashes. DCC2 uses an iterative derivation; the course's sample format is redacted to $DCC2$10240#[ACCOUNT]#[VERIFIER]. Cached sign-in does not imply that services requiring live domain validation will work. DCC values are not directly usable for pass-the-hash. Offline guessing remains a risk, especially weak passwords. The course identifies the protected SECURITY hive cache; do not read or export cached secret data. Review the security policy Interactive logon: Number of previous logons to cache (in case domain controller is not available). Reducing caching has availability consequences for mobile/remote users. No policy changed.

[Microsoft cached logons](https://learn.microsoft.com/en-us/troubleshoot/windows-server/user-profiles-and-logon/cached-domain-logon-information)

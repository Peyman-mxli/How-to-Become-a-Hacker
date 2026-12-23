# Mobile application security

[Classroom](README.md)

The app runs on a user-controlled device and communicates with a backend. A server must independently enforce identity and object policy. Platform sandboxing limits inter-app access, but log files, backups, unintended storage or excessive permissions can still create exposure. A mobile app is not a secure vault merely because its UI conceals data.

| Control area | Example security requirement |
|---|---|
| Storage | Minimize retained sensitive data; use platform-supported protection |
| Cryptography | Select suitable cryptographic mechanisms and key management |
| Authentication/authorization | Verify server-side actor/resource rules; manage session lifecycle |
| Network | Verify certificate chain, hostname and intended encrypted transport |
| Platform | Limit permissions and interactions with other apps |
| Code | Handle errors, dependencies and runtime state safely |
| Resilience/privacy | Evaluate relevant tamper resilience and data collection expectations |

Use approved emulators and synthetic app data. Static inspection reviews manifests/dependencies/source or authorized binaries; dynamic review observes behavior in isolated execution. Certificate validation identifies the server under the trust policy; it does not authorize application-resource reads. Pinning may be appropriate to a threat model but introduces rotation and recovery considerations; it is not a universal requirement.

Android and iOS have different APIs and security architecture; use platform-specific guidance, not assumptions. Free options include Android Studio emulator, JADX and MobSF for owned lab artifacts; iOS hardware/build restrictions can limit practice without suitable tools. No mobile device or application installation required. Reference [OWASP MASVS](https://mas.owasp.org/MASVS/02-Frontispiece/) and [OWASP MAS](https://mas.owasp.org/).

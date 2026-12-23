# MITRE ATT&CK: threat-informed coverage

[Classroom](../README.md)

ATT&CK is a taxonomy and knowledge base derived from documented behavior. Tactics describe adversary objectives; techniques categorize ways of achieving them; sub-techniques increase specificity; procedures describe particular observed implementations. The domains include Enterprise, Mobile and ICS. Platform and relevance matter.

Example: [T1078 Valid Accounts](https://attack.mitre.org/techniques/T1078/) describes use of existing accounts in adversary behavior. At a defensive design level, prioritize identity lifecycle, MFA where appropriate, restricted privileges and anomaly detection. A tabletop can ask whether the organization has appropriate telemetry and response ownership using fabricated event summaries. No credentials, access attempt, evasion or execution is necessary.

An ATT&CK technique ID is not a CVE, severity score, exploit or test authorization. Multiple techniques may relate to one finding; one observed test does not demonstrate every implementation of a technique. Avoid treating a colored matrix as universal proof; MITRE explicitly discourages indiscriminate 100% coverage and leaving out novel behaviors merely because they are absent from the matrix. Record domain, version/date, rationale, control objective, planned evidence and limitations. [MITRE guidance](https://attack.mitre.org/resources/).

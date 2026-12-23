# Incident report template — traffic analysis

[Classroom](README.md)

**Status:** Draft / Pending validation. **Case ID:** [identifier]. **Analyst:** [role]. **UTC time window:** [start — end]. **Authorized scope:** [assets, interfaces, protocols]. **Owner:** [response lead].

## Executive summary
[Observed anomaly, affected assets, confidence, known impact, decision requested. No unsupported attribution.]

## Evidence inventory
| Evidence ID | Source and hash | Acquisition time UTC | Scope and retention |
|---|---|---|---|
| PCAP-01 | [file, SHA-256] | [time] | [authorized working copy] |
| HOST-01 | [approved log export, hash] | [time] | [audit scope] |

## Timeline
| UTC | Evidence ID / frame / event | Direct observation | Interpretation and confidence |
|---|---|---|---|
| [time] | [reference] | [fact] | [hypothesis] |

## Findings
- Finding 1: [what, scope, filter, peer tuple, stream and frame references].
- Corroboration: [independent host log / ticket / process evidence].
- Unknowns: [capture loss, encryption, asymmetric path, clock skew, log coverage].
- Alternative explanations: [approved activity or collection artifact].
- Impact: [confirmed only; potential separate].

## Decision and follow-up
Recommend [authorized investigation/containment option], rationale, business impact, evidence-preservation requirements, approval and owner. Recovery acceptance criteria: [observed validation, monitoring interval and responsible party]. Do not mark actions taken unless independently evidenced.

## Review
Record analyst, reviewer, date, changes and custody notes. Keep raw artifacts private. Avoid personal attribution without corroboration.

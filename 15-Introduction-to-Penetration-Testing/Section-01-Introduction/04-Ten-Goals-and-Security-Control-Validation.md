# Ten goals and security control validation

[Classroom](README.md)

A useful engagement ties each goal to observable criteria, an accountable owner and a decision.

| Goal | Test proposition | Useful evidence and follow-up |
|---|---|---|
| Weakness discovery | A candidate deviates from expected design | Evidence ID, affected build, triage owner |
| Control validation | A dummy role respects the intended boundary | Test matrix, expected/observed response, policy owner |
| Detection and response | An agreed synthetic security event is noticed | Correlated event/alert identifiers, receipt and triage timestamps |
| Real-world impact | A weakness affects a business process | Data classification and affected role, assumptions |
| Remediation | The most consequential verified issues are handled first | Owner, planned fix, due date and retest |
| Due diligence | An applicable security requirement has adequate evidence | Scope and requirement mapping; compliance review separately |
| Awareness | Staff understand common root causes | Training scenario, follow-up action |
| Patch verification | An approved fix changes the vulnerable behavior | Version, package advisory, negative regression test |
| New technologies | New architecture has expected security controls | Pre-release authorization test matrix |
| Baseline | Repeated comparable tests improve understanding | Asset coverage, methodology, unresolved risk and changes |

### Distinguish preventive, detective and corrective controls

A server-side access check is preventive; a security alert is detective; restoring an approved configuration is corrective. A blocked test may establish prevention but not detection. An alert can establish visibility but not prevention. If the blue team receives an agreed dummy event at 10:00:12 UTC and begins triage at 10:02:12 UTC, that is 120 seconds from alert receipt to triage in this single test, not the organization's mean response time.

A failed patch retest can indicate incomplete deployment, backport confusion or a separate root cause. Verify affected version and actual observable policy without increasing impact beyond the authorization. Do not measure improvement by count alone: expanded test coverage may legitimately increase findings.

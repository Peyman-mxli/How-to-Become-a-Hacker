# Prescriptive analysis and incident response

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## Decision process
Prioritize verified risks according to business impact and evidence strength. An authorized incident coordinator chooses containment, evidence preservation, remediation and recovery actions. Capture volatile evidence if policy permits and it will not worsen harm. Isolation can disrupt critical services; document owner approval, impact, exception handling and rollback criteria. Do not blindly disconnect infrastructure or delete evidence.

## Response example
For a confirmed compromised workstation, approved isolation limits onward communication; endpoint investigation determines persistence, applicable credential exposure and root cause. Restore from trusted sources, patch underlying weakness, monitor the affected role and verify no recurrence. Assess alternative transfer paths and expand approved search only when justified. Keep a record of actions and measure response effectiveness.

## Lessons learned
Specify which evidence arrived late, which sensor missed the event, which alert was noisy and who owns each improvement. Add a review date and measurable criterion, such as verified coverage and tested restoration. A recommendation is not a performed action.

## Optional exercise
Draft a decision matrix for suspected versus confirmed transfer and execution. For each recommendation state owner, rationale, risk, evidence and verification. [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

# Business impact and remediation priority

[Classroom](README.md)

Technical severity describes properties of a specific vulnerability; business risk also depends on asset criticality, reachable attack surface, sensitive data, operational dependencies, compensating controls and uncertainty. CVSS v4.0 organizes vulnerability severity into Base, Threat, Environmental and Supplemental groups. Supplemental metrics provide context without changing the CVSS score. Use the official specification for any actual score, retaining the vector and version. Do not invent a score when inputs are missing.

## Teaching-only risk matrix

For an internal workshop, assign likelihood and impact from 1 (low) to 5 (high); multiply them. This is an ordinal teaching heuristic, not a CVSS calculation, probability or expected loss. Establish definitions with the owner. Example: a dummy account data boundary issue scores 4 × 5 = 20; a less exposed outdated noncritical service scores 2 × 3 = 6. Verify both and review business assumptions before ordering work.

| Factor | Question |
|---|---|
| Confidentiality | Could data be read outside its policy? |
| Integrity | Could approved records be changed? |
| Availability | Could a process become unavailable? |
| Reachability | Who can access the affected functionality? |
| Controls | Are monitoring and isolation effective? |
| Confidence | Is the issue observed, inferred or not yet tested? |

Prioritize immediate containment if justified by risk, durable remediation and then an evidence-backed retest. For an authorization defect, implement server-side checks and regression tests for each relevant role rather than hiding a button. Risk acceptance is an owner decision, not a tester decision. Include the residual risk and review date.

**Exercise:** Two issues have the same severity score. One affects a critical external portal and another is isolated from sensitive assets. Explain what information the business owner needs to choose an order. There is no defensible priority based only on the equal score.

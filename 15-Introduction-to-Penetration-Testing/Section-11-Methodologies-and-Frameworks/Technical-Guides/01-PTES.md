# PTES: structuring an engagement

[Classroom](../README.md)

The Penetration Testing Execution Standard organizes work around seven major activities. Use the names as a common vocabulary; in reality, findings may trigger revisions and earlier activities may be revisited.

| Phase | Intended output | Safety check |
|---|---|---|
| Pre-engagement Interactions | Signed permission, objectives, scope, RoE | Confirm authority before work |
| Intelligence Gathering | Authorized asset context | Avoid unapproved direct interaction |
| Threat Modeling | Relevant assets, threat scenarios, trust boundaries | Prioritize by business impact and applicability |
| Vulnerability Analysis | Candidate weaknesses with supporting context | Distinguish hypotheses from proof |
| Exploitation | Minimal authorized validation of impact | Stop at agreed proof boundary |
| Post Exploitation | Bounded assessment of resulting access and impact | Distinct approval for high-risk activity |
| Reporting | Decisions, evidence, limits, prioritized fixes | Protect private information |

Retest, cleanup and remediation can be specified in engagement deliverables; they are not additional named PTES top-level phases. See [unofficial PTES documentation fork](https://pentest-standard.readthedocs.io/en/master/) and [INTERCERT overview](https://www.intercert.com/blogs/penetration-testing-execution-standard-ptes). The original project site was inaccessible during review. Do not present the fork as an official current release. Phase names were corroborated; no claim of universal legal adoption or prevalence is made. A standard does not replace permission or guarantee total coverage.

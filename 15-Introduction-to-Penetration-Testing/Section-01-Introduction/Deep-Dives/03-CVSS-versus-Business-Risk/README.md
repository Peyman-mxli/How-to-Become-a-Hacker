# CVSS versus contextual business risk

[Deep dives](../README.md)

CVSS v4.0 Base metrics describe intrinsic severity, Threat metrics incorporate changing threat factors, Environmental metrics account for deployment context, and Supplemental metrics communicate additional context without changing the score. The official FIRST specification defines scoring. A reported number needs a version, vector and evidence. A teaching matrix such as 1–5 ordinal likelihood times impact is not a CVSS vector and must not be presented as a calibrated probability.

Compare same-score findings on an isolated training host versus an external critical application handling sensitive financial or educational data. Consider real exposure, containment, operational dependency, threat intelligence, confidence and remediation risk. The owner's prioritization might differ from the numeric technical order. Re-evaluate after a compensating control or architecture change. Document rationale, not just a color.

See [FIRST CVSS v4.0](https://www.first.org/cvss/v4.0/specification-document).

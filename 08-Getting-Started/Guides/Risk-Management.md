# Risk management

[Lesson](../01-Infosec-Overview.md) | [NIST SP 800-30 Rev. 1](https://csrc.nist.gov/pubs/sp/800/30/r1/final) | [NIST CSF 2.0](https://www.nist.gov/cyberframework)

Identify assets, threat events, weaknesses, existing controls and stakeholders. Include legal, regulatory, environmental, market and operational risks. Analyze likelihood and impact against explicit assumptions; evaluate relative priority and tolerance; implement treatment with responsible owners; monitor changes and control effectiveness. The learner's five-step model is iterative.

Risk register fields: identifier, asset, scenario, threat, weakness, existing control, likelihood, impact, initial score, owner, selected treatment, planned controls, deadline, residual score, evidence, approval and review date. Risk appetite describes overall willingness to take risk; tolerance operationalizes acceptable variation. Acceptance should be authorized, documented and reviewed. Transfer (insurance/contracts) can leave operational, legal and reputational consequences; avoidance stops a risky activity; mitigation reduces likelihood or impact.

Illustrative ordinal scale 1–5 for likelihood and impact; score product. 1–5 low, 6–11 medium, 12–19 high, 20–25 critical. No universal thresholds or CVSS equivalence. L=4,I=5 gives 20; L=2,I=5 after authorization gives 10. Inherent risk is before controls, residual risk after controls; distinguish current/existing controls from planned controls. Do not invent probabilities from ordinal ranks. If likelihood estimates conflict, record uncertainty and seek evidence. If scoring differs across teams, calibrate criteria and business impact definitions.

PowerShell local example: `$l=4; $i=5; $l*$i` returns 20. Ubuntu: `l=4; i=5; echo "$((l*i))"` returns 20. Variables hold illustrative numbers; multiplication gives the rank. No installation or execution claimed. [Offline risk matrix](../Assets/01-Infosec-Interactive.html).

University case: exposed student records have confidentiality impact, downtime has availability impact, grade changes integrity impact. A risk owner approves residual risk; tester supplies evidence, not unilateral business acceptance. Reassess after schema changes, access policy changes, new vulnerabilities, or failed recovery tests. NIST CSF's Govern, Identify, Protect, Detect, Respond, Recover functions complement continuous risk management.

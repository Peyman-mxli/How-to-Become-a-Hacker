# Explained solutions and rubric

[Practice exam](Practice-Exam.md) | [Classroom](../README.md)

Each item awards one point for the central concept and one for rationale. Accept equivalent accurate answers. No credit for invented outcomes or assumptions of permission.

## 1. What must be established before any direct technical assessment?

Written owner authorization, defined assets/methods, identities, timing, exclusions, safety, evidence handling and contacts.

## 2. Differentiate SOW, RoE and NDA.

SOW: responsibility/deliverables; RoE: operational permitted actions and restrictions; NDA: disclosure obligations, not testing authorization.

## 3. Is passive reconnaissance necessarily anonymous? Why?

No. Providers and other sources can log activity; data processing and privacy risk remain.

## 4. How many IPv4 address values are in a /24? What is not established?

256, from 2^(32−24). It does not establish active host count, ownership, permission or usable host count in all contexts.

## 5. Why does an open port not establish a vulnerability?

It indicates a service exposure observation; applicability, configuration, policy and evidence are needed.

## 6. A scanner result is based on a version string. What uncertainty matters?

Vendor patch backports, actual release/configuration and detection context. Keep candidate until evidence supports disposition.

## 7. What distinguishes vulnerability assessment from controlled validation?

VA identifies and triages weaknesses; controlled validation evaluates a particular approved policy outcome and bounded consequence.

## 8. When should a tester stop an approved validation?

When sufficient evidence exists or upon stop thresholds, unexpected impact or scope uncertainty; escalate and await approval.

## 9. Differentiate privilege escalation and lateral movement.

Greater effective access rights versus crossing system/account boundaries; distinct but may interact.

## 10. Why are post-access objectives not mandatory for every test?

They depend on separate authorization, objectives, risk and necessity. Minimal proof or tabletop may suffice.

## 11. What is a defensible approach to potential exposure of protected data?

Minimize collection, stop further access where unexpected, notify approved contact, use dummy data and preserve authorized evidence custody.

## 12. Differentiate reachability, authentication and authorization.

Connection feasibility, identity assurance and permission to operations/resources respectively.

## 13. Name five elements of a useful proof of concept record.

Scope/test ID, build, preconditions, expected/observed behavior, evidence reference, role or confidence (any five appropriate).

## 14. Distinguish executive summary from technical findings.

Executive: business impact, priorities, scope and limitations; technical: evidence, condition, cause, remediation and verification details.

## 15. Which closure tasks may accompany a report?

Owner-approved cleanup, revocation of test access, protected delivery, retention/disposition and recording of remaining obligations.

## 16. Why is remediation not equivalent to verified retest?

A fix may be implemented but its expected behavior still requires independent evidence in the agreed context.

## 17. A retest has no observed output. Which status is appropriate?

Pending or blocked depending on circumstances; not pass, not confirmed closure.

## 18. Are lifecycle activities strictly linear? Explain.

No. Analysis and gathering recur, evidence/reporting are continuous, some phases overlap or are excluded, and retest may loop after fixes.

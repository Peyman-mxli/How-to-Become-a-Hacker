# Compliance-led scoping and risk

[Classroom](../README.md)

Create a data-flow diagram and inventory. Label each data category, system boundary, dependency, owner and approved testing method. Derive test depth from control objectives: external reach, internal trust boundaries, application access and relevant segmentation. Document explicitly excluded assets, reasoning, residual risk, evidence gaps and authority approving exclusions. Do not silently convert exclusions into passing controls.

| Decision | Evidence needed |
|---|---|
| Applicable | Clause, version, activity and entity role |
| Not applicable | Approved rationale tied to facts |
| Unknown | Missing evidence + owner and deadline |
| In scope | Written authorization, asset and boundary |
| Not tested | Limitation, impact on conclusion, follow-up |

A fictional school portal has synthetic student records, SSO, application, database and third-party notification service. Test-only app accounts may support role-based control evaluation; third-party endpoint is excluded until explicit authorization. A code deployment changes roles; treat as change-review input and decide whether to retest. Separate technical severity from regulatory relevance. A vulnerable system or authorized dummy proof is not necessarily a reportable breach. Contact legal/data/security owners; do not make unqualified penalties claims. Critical-system restrictions require safe alternatives or explicit deferment with risk owner approval.

## Knowledge check

Identify an applicable source, a control objective, evidence, a responsible owner and at least one limitation. [All primary references](../../05-Compliance-and-Penetration-Testing.md#primary-references).

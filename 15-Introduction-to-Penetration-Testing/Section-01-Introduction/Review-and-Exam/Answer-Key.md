# Explained model answer key

[Exam](Exam.md) | [Classroom](../README.md)

Two points per question: 2 for correct reasoning and requested evidence/caveat, 1 for partly correct reasoning, 0 for incorrect or absent answer. For question 7, one point per correct calculation; question 8 one for result and one for explanation. For question 4 one for coherent sequence and one for iteration/authorization. Suggested independent self-review threshold 18/24 (not an official HTB grade).

## 1. Why is a publicly reachable website not automatically an authorized target?

Reachability describes technical access, not permission. Obtain written owner authorization, verify scope and third-party restrictions; stop if uncertain.

## 2. A scanner flags an old banner. Explain two reasons why the issue is not yet a confirmed exploitable vulnerability.

Banner could be inaccurate or a fix could be backported; exposure or prerequisite could be absent. Confirm deployed build and advisory applicability and, where approved, safe validation.

## 3. State the expected deliverable of pre-engagement and two stop conditions.

Written scope and RoE including permitted methods, time, contacts and constraints. Unexpected sensitive information, system instability, scope uncertainty or elapsed window are valid examples.

## 4. Order eight logical lifecycle phases and explain why iteration may be appropriate.

Pre-engagement, information gathering, vulnerability assessment, exploitation, post-exploitation, lateral movement, proof of concept, post-engagement. New evidence can require another discovery/review cycle; scope changes still need approval.

## 5. An agreed role policy says A cannot see B's fictional record, but an approved test observes allow. State the narrow observation and one remediation.

A could read B's seeded record in the tested build/configuration. Enforce backend resource ownership/role policy and add regression cases; do not infer universal compromise.

## 6. What is the difference between preventive and detective controls? Give a fictional example of each.

Preventive controls stop a policy violation, e.g. server-side authorization. Detective controls notice and report it, e.g. alert on an agreed test event. An alert alone does not prove blocking.

## 7. An event occurs at 10:00:00 UTC, alert at 10:00:12, triage begins 10:02:12. Compute event-to-alert and alert-to-triage.

12 seconds and 120 seconds. The result applies only to this exercise; no mean response claim.

## 8. For teaching matrix likelihood 4 and impact 5, calculate the score and explain why it is not CVSS.

20. Ordinal multiplication is a classroom prioritization heuristic; CVSS has defined metrics and calculation, and business risk also involves context.

## 9. Explain what the MOVEit case teaches without claiming advance testing would guarantee prevention.

Managed transfer systems matter to attack surface and data security. Inventory, secure engineering, patch response and monitoring are complementary; zero-day discovery and engagement coverage are uncertain.

## 10. What information distinguishes a useful report from a raw scanner export?

Scope/build, intended control, expected and observed behavior, evidence, confidence, risk rationale, limitations, actionable remediation and retest; audience-appropriate summary.

## 11. A patch ticket is closed. What is necessary to label a finding fixed?

Retest the approved formerly failing cases and legitimate behavior on the identified build; record evidence and residual uncertainty, not ticket status alone.

## 12. A second pentest finds more issues than the first. Does that prove security worsened? Explain.

No. Compare scope, methods, dates, coverage and assets; expanded testing can uncover existing issues. Assess new, resolved and remaining risks, with monitoring and change context.

If unsure, revisit the corresponding chapter. All scenarios and answers are original review material, not restricted assessment content.

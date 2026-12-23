# Personal methodology — proposed v0.1

[Classroom](README.md) | [Study workflow](../../STUDY-WORKFLOW.md)

This planning template is inspired by the learner's portfolio workflow. It is a suggested reusable learning method, not evidence of performance or permission to assess any target.

## Engagement gate and work sequence

1. Record scope, owner, authorization revision, time window, constraints, data rules and stop contact. Hold if unclear.
2. Define a lifecycle backbone (PTES or NIST assessment phases) and relevant specialized references.
3. Identify assets and trust boundaries using approved information only; record knowledge gaps and exclusions.
4. Create threat hypotheses and map relevant WSTG or ATT&CK references; choose benign, bounded evidence criteria.
5. Perform only authorized assessment steps, log actual output, distinguish candidate findings from validated ones, stop at proof boundary.
6. Record limitations and safe remediation guidance, review scope and reporting, retest only when authorized.
7. Review what was learned, revise checklist/script version and preserve historical notes. Obtain separate approval for changes to permitted work.

## Separate checklists

| Web | Network | Information gathering |
|---|---|---|
| Owner/roles and authorized endpoints | Owner and authorized segments | Approved information sources |
| Sessions and access policy | Intended trust boundaries | Source reliability and dates |
| Input handling and business rules | Expected services and control rules | Data minimization |
| Error logic and data protection | Evidence visibility and exclusions | No out-of-scope interaction |
| API and client-side relevance | Logging and change limits | Uncertain ownership means hold |

## Note template

Test ID, method revision, framework/version, objective, authorization ref, environment, permitted method, expected result, observed output, evidence ID, status, confidence, impact, limitations, owner feedback, remediation and retest decision. Never place private client details or real HTB assessment solutions in public GitHub.

## Revision log

v0.1 — proposed initial template; no actual engagement performed. Add subsequent entries only after review. For each revision record date, reason, reviewer, changed fields and validation. Do not retroactively label planned tests completed.

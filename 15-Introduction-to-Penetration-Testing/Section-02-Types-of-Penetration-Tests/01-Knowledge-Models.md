# Starting-knowledge models

[Classroom](README.md)

A knowledge model is a contract about initial visibility, not a permission model. All assessments need written authorization and exact scope, including black-box tests. The owner may identify allowed targets without revealing architecture or credentials. The term gray-box is also spelled grey-box.

## Dimensions of visibility
| Information | Black-box | Gray-box | White-box |
|---|---|---|---|
| Authorized asset identities | Yes, scope must exist | Yes | Yes |
| Source code | Not supplied | Selected components, if agreed | Extensive relevant code |
| Architecture/configuration | Unknown internally | Partial | Detailed, subject to accuracy |
| Seeded credentials | None or separately agreed starting access | Limited role | Approved role set if relevant |
| Deployment knowledge | Observed only | Selected facts | Deployment maps and configuration as approved |

Black-box tests can provide realistic observations but may be constrained by discovery cost and unknown paths. Gray-box balances realistic restricted access with targeted testing. White-box often helps locate root causes and evaluate code paths more efficiently, but a design document might not match running configuration. No category assures complete detection.

### Worked conceptual comparison
A fictional application has a public login and a separate authenticated record area. With no design documents, the evaluator can describe visible intended behavior and uncertainty. With two seeded roles and a permission map, the evaluator can compare expected access decisions. With source and config, the reviewer can inspect where policies are enforced and propose regression tests. Combine design evidence with authorized runtime evidence for strong confidence.

### Pitfalls
Do not treat more knowledge as authorization to leave scope. Distinguish knowledge of a role from possession of its credential. A public target name is an allowed-target identifier, not necessarily internal information. A tester's general experience is not prior target knowledge. Never convert a failed observation into proof of absence.

References: [CREST guide](https://www.crest-approved.org/wp-content/uploads/2023/04/A-Guide-to-Penetration-Testing-2022.pdf), [OWASP WSTG introduction](https://wstg.owasp.org/stable/2-Introduction/).

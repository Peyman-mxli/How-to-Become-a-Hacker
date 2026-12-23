# Authorization, scope and rules of engagement

[Classroom](README.md)

An engagement is a controlled project. A service's public availability, IP address, ownership claim, or a client's request alone is not evidence that every action is permitted. Obtain explicit authorization from the appropriate asset owner and confirm any separate permission needed for third-party hosting or shared services. Legal obligations depend on jurisdiction, contract and facts; seek qualified review for uncertain cases.

## Ready-to-test checklist

| Control | Example for a fictional test |
|---|---|
| Authorizing owner | Designated owner signs off |
| Named targets | Isolated staging portal and fictional test identities |
| Excluded targets | Production, other tenants, external vendors |
| Time | Agreed start and end; UTC recorded |
| Techniques | Read-only checks and minimal dummy-record validation |
| Explicit prohibitions | No real data extraction, service disruption or persistence |
| Communication | Named emergency contact, status cadence |
| Stop rule | Unexpected real data, instability, unclear asset ownership |
| Data handling | Redaction, restricted storage, expiry and destruction |
| Cleanup and retest | Owner verifies rollback or removal of test artifacts |

Record written change approvals before expanding scope. If an unexpected shared hosting address appears, halt that activity and ask the owner. Keep all interactions within agreed limits, even if a vulnerability seems severe. A bug bounty policy is its own authorization and scope instrument, not unlimited authorization.

**Original example:** a portal test allows account A and account B with seeded mock records. A feature points to production. Do not follow the redirect to test production; record the observation and request a scope clarification.

**Quality checks:** Who can stop testing? Is access to personal information necessary? Are monitoring notification exceptions documented? Is the report recipient authorized? Can the test evidence be safely reproduced without live secrets?

# Security posture and defense in depth

[Classroom index](../README.md)

Security posture is the combined state of assets, exposures, protective controls, detection, response and organizational practices. A scanner lists candidates; controlled validation connects a weakness to an affected security property.

| Layer | Expected outcome | Evidence |
|---|---|---|
| Identity | Only intended identities authenticate | Controlled login outcome |
| Authorization | Identity accesses only permitted objects | Two dummy accounts and policy outcome |
| Network | Trust boundaries restrict routes | Approved boundary check |
| Patching | Vulnerable components removed or mitigated | Version inventory and applicability check |
| Monitoring | Activity detected and attributed | Correlated event and alert |

A fictional clinic's mock medical record crosses a role boundary. Record confidentiality impact, test identity, expected and observed outcomes, and request a server-side authorization fix. MFA reduces account compromise but cannot fix incorrect per-object policy. Network isolation reduces reach, not application-level access. A compensating control may reduce residual risk without being equivalent to the primary control. Record scope, assumptions, evidence confidence and owner. Reassess when exposure changes. Never use real patient records just to prove impact.

**Review prompt:** State the expected outcome, evidence and at least one limitation before drawing a conclusion.

## Reference material

See the [lesson references](../../04-Penetration-Test-Benefits.md#references).

# Validating security controls

[Classroom index](../README.md)

Separate control design adequacy, implementation and operating effectiveness. Installation is not evidence that a control works under tested conditions.

| Objective | Observation | Interpretation |
|---|---|---|
| Deny forbidden action | Synthetic action blocked | Prevention observed for case |
| Record event | Correlated log exists | Visibility, not necessarily alert |
| Notify analyst | Routed alert | Detection, not prevention |
| Respond | Approved exercise ticket/disposition | Response under exercise conditions |
| Restore | Integrity and timing evidence | Recovery, tested separately |

Write expected outcome before testing. Record environment, build, timestamp, role, conditions, evidence ID and limitations. If prevention blocks an action, a separately authorized exercise may be needed to evaluate downstream detection; do not bypass scope. If evidence is insufficient, mark untested/inconclusive rather than claiming failure or success. Separate pass, fail, untested and excluded. Coverage uses authorized planned cases; observed match uses observed cases only.

**Review prompt:** State the expected outcome, evidence and at least one limitation before drawing a conclusion.

## Reference material

See the [lesson references](../../04-Penetration-Test-Benefits.md#references).

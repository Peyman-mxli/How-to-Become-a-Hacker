# Evidence confidence and root cause

[Deep dives](../README.md)

Observation: a seeded test account can view a seeded record that policy says should be denied. Inference: similar endpoints might share the issue. Hypothesis: service-layer enforcement is missing. Root cause remains unconfirmed until authorized code/config review corroborates it.

A well-designed test guards against confounders: test data may have group membership, a stale session might retain an old role, a cache could serve confusing output, and a test build may differ from production. Document test roles and scope, and compare allowed and disallowed cases. Repeat only as needed within authorization. Do not convert a single success to an unbounded impact claim.

For a negative test, document the exact role, build, method and withheld result. That result does not prove unrelated routes are secure. For uncertain evidence, label it inconclusive; do not bury uncertainty inside a confident title.

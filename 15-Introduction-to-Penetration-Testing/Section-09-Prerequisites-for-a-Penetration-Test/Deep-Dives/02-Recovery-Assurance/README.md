# Recovery assurance versus job success

[Deep-dive index](../README.md) | [Classroom](../../README.md)

A backup can be present but inaccessible, inconsistent, missing keys or dependencies, or too slow to restore. Evaluate the owner-approved recovery plan at system and service levels: service identity, database, configuration, integrity, access controls, DNS/routing prerequisites and an isolated restore rehearsal. Test data should be synthetic whenever suitable.

RPO and RTO are objectives; observed gap and elapsed restoration are evidence. A 5-minute gap can pass RPO while a 2-hour restoration fails a 1-hour RTO. Restore sequencing and dependencies matter. Recovery verification is not the same as proving penetration-test permission. Avoid any unapproved restoration, snapshot modification or destructive operation.

# Business continuity, recovery and reputation

[Classroom index](../README.md)

Business continuity keeps essential activity available during disruption. Disaster recovery restores technology and data. RTO is a target recovery duration; RPO is a recovery-point target measured in time. Neither is an achieved outcome until measured in an approved scenario.

A fictional school portal has RTO 4 hours and RPO 1 hour. A tabletop estimates 3 hours and 80 minutes of data loss: recovery-duration target met in the estimate, recovery-point target missed. A tabletop is not a real restoration. In a permitted synthetic restore exercise, compare incident time with restored artifact timestamp, record elapsed time and integrity tests. Do not induce production outages.

Dependencies include identity, DNS, certificates, storage, staff and third-party availability. Findings can highlight recovery bottlenecks. Test restoration, failover and communications separately with rollback plans. Record excluded dependencies and limitations. Trust depends on reliable operations, privacy and honest communications; absence of reports is not proof of security.

**Review prompt:** State the expected outcome, evidence and at least one limitation before drawing a conclusion.

## Reference material

See the [lesson references](../../04-Penetration-Test-Benefits.md#references).

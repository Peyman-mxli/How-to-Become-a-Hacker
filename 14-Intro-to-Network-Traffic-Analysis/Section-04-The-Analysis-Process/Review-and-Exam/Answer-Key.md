# Explained model answers — The Analysis Process

[Practice exam](Exam.md) | [Classroom](../README.md)

Each numbered answer explains the reasoning, rather than merely naming a term. Equivalent technically sound language is acceptable. Questions and model answers are original, with fictional scenarios; they are not restricted HTB questions.

## 1. A mirror link can receive 1 Gb/s while source traffic totals 1.4 Gb/s. What risk arises?

**Model answer:** The copied aggregate exceeds destination capacity; mirror copies can be dropped even while the forwarding network remains healthy. Check counters and visibility.

## 2. A proposed inline inspection device fails closed. Explain availability risk and what to plan.

**Model answer:** Failure can stop traffic. Review business impact, approved failure policy, capacity, redundancy, bypass or rollback according to organizational requirements.

## 3. What distinguishes passive alerting from inline prevention?

**Model answer:** A passive IDS observes and alerts without forwarding traffic; an IPS can enforce on traffic traversing it. Placement, false positives and failure impact differ.

## 4. A database server sends 4.5 times its normal bytes to a backup service. Why should context come before isolation?

**Model answer:** Scheduled backups may account for the increase. Verify owner, schedule, peer and endpoint logs, then consider authorized actions based on evidence.

## 5. How do short snaplen and packet drops differ?

**Model answer:** Snaplen truncates individual stored packets, potentially hiding payload. Drops omit whole observations. Both limit inference but require different diagnostics.

## 6. Why use multiple comparable baseline windows?

**Model answer:** A single window may omit legitimate workday/off-hour/maintenance variation. Repeated role-aware windows provide context; avoid normalizing unreviewed unexpected changes.

## 7. What does an evidence hash establish, and what does it not?

**Model answer:** It fingerprints exact bytes and supports integrity comparisons. It does not prove that the sensor captured complete or authentic network reality.

## 8. Suggest three independent evidence sources to review after a suspicious peer flow.

**Model answer:** Asset/change inventory, authentication/endpoint process telemetry, firewall policy or application logs. Confirm time alignment and scope; compare independent observations.

## References

- https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html
- https://csrc.nist.gov/pubs/sp/800/61/r3/final

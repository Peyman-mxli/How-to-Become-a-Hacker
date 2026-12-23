# Continuous improvement and retesting

[Classroom index](../README.md)

Assessment creates a loop: baseline, validate, assign, remediate, retest, monitor. Preserve stable finding IDs and distinct timestamps.

| State | Transition criterion |
|---|---|
| Open | Confirmed finding or investigation |
| In progress | Owner accepted work |
| Ready for retest | Claimed remediation and deployed version known |
| Closed verified | Retest passes agreed objective |
| Accepted risk | Authorized decision with rationale/review date |
| Reopened | Regression or failed retest |

A change ticket alone is not closure evidence. Link newly found issues without erasing history. Falling finding counts may reflect smaller scope: compare equivalent coverage and conditions. Track verified closure fraction, retest lag, overdue risk and coverage with denominators. Combine periodic assessments with secure development, monitoring, change review and patching. Do not promise complete discovery.

**Review prompt:** State the expected outcome, evidence and at least one limitation before drawing a conclusion.

## Reference material

See the [lesson references](../../04-Penetration-Test-Benefits.md#references).

# Remediation support and independent retesting

[Classroom](../README.md)

Remediation means implementing a change. Retesting means comparing the resulting observed security behavior with agreed expectations. Track owner, corrective design, build/commit, deployment, test identity, scope, test date and evidence. Verify both positive permitted and negative denied cases where relevant. Related regression checks may reveal new issues but no finite test guarantees their absence.
 
Use statuses pending, blocked, failed, passed or excluded. If the original issue still appears, leave open; if the test could not run, leave pending or blocked, not closed. A successful retest only supports closure of that specific finding for that context. New issues deserve separate scope and records.

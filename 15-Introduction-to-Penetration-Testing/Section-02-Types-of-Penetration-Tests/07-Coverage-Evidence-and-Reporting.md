# Coverage, evidence and reporting

[Classroom](README.md)

A type label alone is an inadequate report. Describe actual initial information, scope, vantage point, approved role, build and technique. If new information is released, record a phase boundary. A black-box test's discovery results might be useful to guide later review, but comparisons must disclose dependency.

| Test case identifier | Knowledge/vantage | Policy | Observation | Status |
|---|---|---|---|---|
| DEMO-01 | External / gray-box | Customer sees own record | Simulated allow | Matches in fictional dataset |
| DEMO-02 | External / gray-box | Customer cannot see other record | Simulated deny | Matches in fictional dataset |
| DEMO-03 | Internal / gray-box | Employee cannot reach restricted service | No observation | Unmeasured |
| DEMO-04 | Internal / white-box | Rule matches approved map | Simulated mismatch | Candidate for authorized validation |

Report absence of observation as untested, not a pass. Different test types may duplicate findings; consolidate root cause where justified while preserving supporting evidence and contexts. A mismatch in a tabletop matrix is not evidence of a real unauthorized access. Severity does not depend on test label alone. Show assumptions, evidence confidence, remediation and comparable retest conditions.

## Coverage denominator
If a fictional plan defines six cases, four observed and two unmeasured, coverage is 4/6 = 66.67% of those defined cases, not 66.67% of every possible attack path. If three of four observations match policy, observed match rate is 75%. Keep percentages and their denominators separate. Include unmeasured cases and risk-based reasons to follow up.

If the asset owner gives access to a white-box reviewer but actual observations come from a different build, state both. If physical findings contain sensitive materials, sanitize and restrict distribution; avoid reproducing real content. Good reporting is actionable and accurate rather than exhaustive-looking.

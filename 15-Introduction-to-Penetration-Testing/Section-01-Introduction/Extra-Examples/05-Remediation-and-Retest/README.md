# Risk prioritization and remediation retest

[Examples](../README.md)

A fictitious customer portal has finding F-01 (verified dummy role separation defect, likelihood 4 impact 5) and F-02 (isolated test configuration weakness, likelihood 2 impact 3). Teaching matrix scores 20 and 6; the higher value suggests review of F-01 first, but the owner must evaluate real exposure, mitigations and deadlines.

**Procedure:** assign owners, propose restrictive server-side validation and least privilege respectively, document target retest dates, and add a regression check for valid access. **Expected:** F-01 retest observes deny for unauthorized dummy role and allow for the intended role; mark verified only when observed. F-02 remains pending until tested. **Common mistake:** treating an ordinal product as actual quantitative risk, or marking an issue fixed because a ticket was closed. Cleanup: fictional data only.

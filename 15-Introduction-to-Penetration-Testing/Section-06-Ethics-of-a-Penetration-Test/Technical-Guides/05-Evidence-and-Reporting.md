# Traceable findings and objective reporting

[Classroom index](../README.md)

Split a raw observation into evidence, interpretation and conclusion. An HTTP status or scanner label alone is not proof of unauthorized access. An evidence record includes test ID, UTC timestamp, author, scope reference, tool version, sanitized context, output reference and confidence. Maintain restricted originals separately from the publication copy. Record failures and untested cases.

A finding should include title, affected scoped asset, expected control, observed behavior, consequence, likelihood/exposure context, assumptions, evidence reference, recommendation, owner and targeted retest. A severity framework communicates technical properties, not the entire business risk. Do not present a hypothetical effect as an observed breach. An executive summary separates key risks, coverage and decision requests; technical appendix supports reproduction with safe dummy records.
 
For a school role feature, report a failed ownership rule using two fictional records and document server-side object authorization as a correction. Retest both allowed and denied paths without collecting production data. [OWASP WSTG reporting](https://wstg.owasp.org/stable/5-Reporting/README/).

# Assessment lifecycle and deliverables

[Classroom](README.md)

The lifecycle is driven by evidence and approval gates. This educational mapping uses eight stages from the lesson, not a universal requirement. A project can end at validation if impact exploration is prohibited.

1. **Pre-engagement:** write objectives, asset list, technique boundaries, deadlines and evidence rules. Example artifact: a scope decision log.
2. **Information gathering:** inventory authorized routes, service relationships and access roles with owner-provided material. Record gaps; do not assume discovery authorizes a target.
3. **Vulnerability assessment:** compare configuration and design to intended security requirements, triage tool output, write a test hypothesis.
4. **Exploitation/validation:** test one hypothesis with an approved minimal controlled procedure, preferably in an isolated environment and using artificial records. Capture expected and observed results.
5. **Post-exploitation/impact analysis:** assess data categories, privileges and business process consequences; do not assume all reachable resources are affected. Avoid retaining data or creating persistent access.
6. **Lateral movement analysis:** reason about approved trust boundaries; use architecture and simulated access in introductory work. No new hosts or accounts are tested without explicit scope.
7. **Proof of concept:** produce a sanitized reproducible minimal demonstration, version/context, evidence identifier, counterfactual and limitations.
8. **Post-engagement:** deliver technical and executive reporting, clean up, prioritize fixes, agree retest.

### Decision gates

If a hypothesis fails, record a negative result with prerequisites. If it succeeds, stop at the agreed proof threshold. If it cannot be tested, mark it unverified rather than definite. New information can require returning to design review; changing the target or technique requires approval. Track which facts are observed and which consequences are inferred.

**Crosswalk:** NIST SP 800-115 treats planning, execution and post-execution as assessment phases and separately discusses penetration testing. OWASP WSTG identifies web-focused test domains. Choose methods appropriate to the assets, not just the names of methodology stages.

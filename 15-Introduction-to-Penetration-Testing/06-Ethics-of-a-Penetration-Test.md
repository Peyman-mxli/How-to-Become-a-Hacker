# Section 06 — Ethics of a Penetration Test

[Module index](README.md) | [Previous lesson](05-Compliance-and-Penetration-Testing.md) | [Expanded classroom](Section-06-Ethics-of-a-Penetration-Test/README.md)

## Objectives and prerequisites

Review authorization and scope in Sections 1–3, business risk in Section 4 and obligations in Section 5. Explain why professional conduct is a technical safety control, make authorization and stop decisions, select minimum evidence, build an accountable activity trail and communicate actionable remediation. Every exercise here is fictional, offline and optional; no third-party testing or personal data is necessary.

## Ethics is part of the engineering process

The ability to find a security weakness is different from the right to investigate it. A professional security assessment combines permission, competence, proportionality, honesty and accountability. Prevent harm to confidentiality, integrity, availability and human welfare. Confidential information remains protected after an assessment ends, including findings, credentials and business information; an authorized reader is not automatically an authorized publisher.

An isolated training instance can be designed for learning and reset after mistakes within its assigned scope. This is not permission to affect shared infrastructure, neighboring systems, other accounts or restricted course material. Read platform-specific constraints. An accident does not turn every training action into misconduct; hiding an accident undermines trust.

![Eight-panel ethical assessment decision atlas](Section-06-Ethics-of-a-Penetration-Test/Visuals/ethics.svg)

| Situation | Professional decision | Why |
|---|---|---|
| An explicitly allowed low-risk test in a current window | Perform only the approved method with minimal evidence | Authorization and proportionality |
| A linked payment provider not listed in scope | Pause and ask the designated owner for written clarification | Dependency is not permission |
| Availability warning during an approved test | Stop, notify, preserve the relevant activity record | Minimize impact and coordinate mitigation |
| Test record exposes real personal information | Stop acquisition; avoid copying or uploading it; notify through the approved channel | Data minimization and confidentiality |
| A possible vulnerability with incomplete proof | Label the observation and its uncertainty | Honest risk communication |
| Authorized people-focused exercise causes distress | Stop and use agreed employee support/escalation channels | Human welfare and psychological safety |

## Authorization and accountability

Written authorization identifies the correct resource owner, target identifiers, test accounts, allowed methods, explicit exclusions, time window/time zone, contacts, handling rules, stop conditions and change procedure. A contract or statement of work (SOW) records deliverables and responsibilities; rules of engagement (RoE) translate authorization into operational decisions. A non-disclosure agreement (NDA) protects information but is not testing permission. An asset owner may lack authority over underlying provider systems. Validate ownership and dependencies.

Discovery outside scope is a reason to stop, not a reason to validate impact. Do not assume public exposure, a wildcard, a bounty program or curiosity allows testing. Read the current policy. If a mistake occurs, halt the relevant activity, report promptly and supply factual context, coordinate approved containment and wait for authorization before restarting. Do not delete logs or conceal behavior.

## Data life cycle

Classify evidence before collecting it. Prefer synthetic identities, test-account records and minimal redacted observations; preserve sensitive evidence only when explicitly necessary under approved storage and access rules. Record provenance, UTC time, test context and an integrity digest if useful. Hashes establish a comparison against a trusted prior digest, not confidentiality, authorship or truth. Keep secrets and original confidential evidence outside a public repository.

Retention and disposal require an approved plan, including applicable legal obligations, litigation holds, client instructions, backups and cloud-managed copies. A simple file deletion is not a universal sanitization guarantee. GDPR applies where its territorial/material requirements are met; HIPAA applies to relevant covered entities/business associates and protected information, not every system. Follow responsible privacy and legal guidance; this is not legal advice.

## Professional reporting and human safety

Communicate urgent credible issues via the agreed secure channel without waiting for the final report. Include status reports, scope changes, limitations and evidence confidence. Distinguish a candidate issue from validated impact; prioritize by affected assets, likelihood, consequences and compensating controls. Explain practical corrections and a bounded retest. Do not inflate severity to sell work, imply a breach without evidence, or guarantee a clean test means no vulnerabilities.

A human-awareness exercise needs explicit approval, a low-stress design, emergency support and a non-punitive learning plan. Use aggregated reporting when feasible, avoid coercion, real credential collection or humiliating individual rankings, and define stop conditions and support routes. For this classroom all role scenarios are tabletop-only; no real employee contact or deception.

## Trust as a reusable security control

Security professionals are entrusted with unusually sensitive access. Demonstrate reliable decisions, documented boundaries, respectful communication, correction of errors and honest uncertainty. Unauthorized activity may result in contractual, disciplinary, civil or criminal consequences depending on the facts and jurisdiction; certification actions are not automatic and depend on the applicable body's rules. Protect both the client and people affected by the engagement. Build the same habits in bug bounty programs and in fictional development scenarios inspired by school administration systems; no claim about the actual UniTrack or ProTrack-MX deployments is made.

## References and applicability
- [NIST SP 800-115: Technical Guide to Information Security Testing and Assessment](https://csrc.nist.gov/pubs/sp/800/115/final) — methodological guidance, including planning and rules of engagement.
- [CREST Defensible Penetration Test](https://www.crest-approved.org/wp-content/uploads/2022/08/CREST-Defensible-Penetration-Test-CDPT-USA.pdf) — engagement governance, competence and documented conduct.
- [ISC2 Code of Ethics](https://www.isc2.org/Ethics) — professional welfare, duties and accountability; its formal disciplinary process applies to members.
- [GDPR, Articles 5, 6, 17 and 32](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) — applicable processing principles, lawful basis, qualified erasure rights and safeguards.
- [HHS HIPAA disposal guidance](https://www.hhs.gov/hipaa/for-professionals/faq/what-does-hipaa-require-of-covered-entities-when-they-dispose-information/index.html) — applicable protected health information safeguards and disposition policies.
- [NIST SP 800-88 Rev. 2: Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (2025) — organizational sanitization program and assurance, not a universal deletion command.
- [OWASP WSTG: Reporting](https://wstg.owasp.org/stable/5-Reporting/README/) — evidence and remediation communication.
- [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines) — distinguish permitted Tier 0/retired content from restricted material; this independent portfolio keeps assessment answers private regardless.
- [HTB Documentation and Reporting module](https://academy.hackthebox.com/module/details/162) — related learning recommendation; full free access not independently established. Do not purchase it for this lesson.

## Section status

One English conceptual assessment candidate supplied privately after matching independent source corroboration; 20 available question XP. No mandatory practical in the supplied Section 6 page. Section-completion XP not visible in the supplied material; do not infer it. Acceptance and earned XP unverified. No test, installation, actual personal information, employee contact or external target. All classroom material is original, and no private graded answer is published.

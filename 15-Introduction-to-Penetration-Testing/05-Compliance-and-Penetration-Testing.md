# Section 05 — Compliance and Penetration Testing

[Module index](README.md) | [Expanded classroom](Section-05-Compliance-and-Penetration-Testing/README.md)

## Learning goals and prerequisites

Review [testing foundations](01-Introduction.md), [testing types](02-Types-of-Penetration-Tests.md), [domains](03-Areas-and-Domains-of-Testing.md) and [business benefits](04-Penetration-Test-Benefits.md). Learn to identify applicable requirements, distinguish binding rules from attestations and guidance, define evidence boundaries, map findings to controls, create a testing calendar, and report responsibly. This is independent education, not legal advice or a determination of any real entity's obligations. Verify current authoritative texts, dates and applicability with the responsible compliance professional.

## Framework map

| Region/context | Framework | Testing relationship and caveat |
|---|---|---|
| Global payments | PCI DSS 4.x | Applicable internal/external tests every 12 months and after significant change; correct and retest findings; scope and segmentation matter |
| US health | HIPAA Security Rule | Risk analysis and periodic evaluation of safeguards protecting ePHI; the currently cited rule does not impose a universal annual pentest; 2025 proposal is distinct |
| Service assurance | SOC 2 | AICPA attestation criteria; testing can substantiate controls but no universal statutory annual pentest requirement |
| US FTC-regulated finance | GLBA Safeguards Rule | Conditional annual pentest and six-month vulnerability assessment if no effective ongoing monitoring/detection; relevant exemption under 314.6 |
| EU privacy | GDPR | Art. 32 effectiveness assessment based on risk; Art. 3 applicability is not citizenship-only |
| EU network/system security | NIS2 | Risk-management effectiveness; national transposition and sector-specific 2024/2690 testing policy; no blanket annual test |
| UK privacy | UK GDPR / Data Protection Act 2018 | Risk-appropriate regular assessment; pentest where suitable |
| England health and care | NHS DSP Toolkit | Sector and edition-specific testing evidence; check applicable profile, assessment year and framework |
| India regulated finance | RBI IT governance directions 2023, §26 | Relevant critical or customer-facing DMZ systems: VA every six months, PT every 12 months and lifecycle testing; other systems risk based |
| Brazil privacy | LGPD Art. 46 | Technical and administrative security safeguards; no blanket annual pentest stated in Art. 46 |

PCI DSS applies internationally through payment-industry compliance programs; assess the appropriate entity and SAQ rather than treating it as a US statute. NIS2 is the successor to the original NIS Directive. A law, a regulator's implementing rule, a payment standard, an attestation engagement and a sector toolkit are not interchangeable. Authorities may update rules; record versions rather than relying on a mnemonic.

![Original compliance methodology panels](Section-05-Compliance-and-Penetration-Testing/Visuals/compliance.svg)

## Methodology: scope, documentation and risk

1. Identify entity, jurisdictions, regulator, service, relevant data flows, contracts, applicable edition and requirements. Document unknowns and owner-approved applicability/exclusions.
2. List scoped assets and dependencies; establish signed authorization, permissions, test depth, windows, data-handling and safety stop conditions. Compliance does not grant permission to test.
3. Map each requirement to a control objective and test case; evaluate realistic risk (technical severity, affected business processes, regulated data and evidence confidence). A failed control is not automatically a legally established breach.
4. Collect minimal safe evidence with timestamps and stable IDs; preserve versions, limitations, and distinction between not tested and not applicable.
5. Report findings, remediation priority and owner, then independently retest the relevant objective. Integrate changes, recurrence and review dates into GRC.

## Report structure

Executive summary for leadership; scoped technical findings for owners and auditors; requirement references with interpretation caveats; remediation and retest guidance; and any required attestations completed by eligible parties. A pentest report alone is not an audit opinion, PCI Attestation of Compliance (AOC) or certification. A hash establishes integrity relative to a trusted digest, not truth. Disclose test limitations and use restricted evidence handling.

Potential consequences of noncompliance depend on the applicable rule, facts, authority and enforcement process: contractual restrictions, corrective action, penalties, oversight, reputational harm, loss of business or licensing effects. They are not automatic or quantifiable from a vulnerability alone. Treat critical-system safety, time constraints and repeatable assurance as core test-design inputs. GRC integrates governance (accountability), risk (prioritization) and compliance (obligations/evidence).

## Classroom

[Guides and examples](Section-05-Compliance-and-Penetration-Testing/README.md) | [Command reference](Section-05-Compliance-and-Penetration-Testing/Command-Reference.md) | [Evidence worksheet](Section-05-Compliance-and-Penetration-Testing/Evidence-Worksheet.md) | [Offline classroom](Section-05-Compliance-and-Penetration-Testing/Visuals/classroom.html) | [Independent exam](Section-05-Compliance-and-Penetration-Testing/Review-and-Exam/Practice-Exam.md)

## Primary references

Checked December 23, 2026; some supporting documents are edition-specific or historical. The HHS website lists the 2025 change as a proposal; this lesson does not predict final rule status. For production decisions obtain the current official version and authorized owner review.

- [PCI SSC v4.0.1 revision](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1)
- [PCI DSS v4.0 SAQ D service providers (historical edition, requirements 11.4.2–11.4.4)](https://listings.pcisecuritystandards.org/documents/PCI-DSS-v4-0-SAQ-D-Service-Provider.pdf)
- [PCI SSC significant change FAQ 1317](https://www.pcisecuritystandards.org/faqs/1317/)
- [PCI SSC SAQ eligibility FAQ 1133](https://www.pcisecuritystandards.org/faqs/1133/)
- [HHS Security Rule and rule history](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [HHS risk analysis/evaluation guidance](https://www.hhs.gov/sites/default/files/ocr/privacy/hipaa/administrative/securityrule/riskassessment.pdf)
- [HHS proposed rule fact sheet (proposal, not effective rule)](https://www.hhs.gov/hipaa/for-professionals/security/hipaa-security-rule-nprm/factsheet/index.html)
- [AICPA Trust Services Criteria, 2022 revised points of focus](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022)
- [FTC Safeguards Rule guide](https://www.ftc.gov/business-guidance/resources/ftc-safeguards-rule-what-your-business-needs-know)
- [16 CFR Part 314, 2025 edition, sections 314.4 and 314.6](https://www.govinfo.gov/content/pkg/CFR-2025-title16-vol1/pdf/CFR-2025-title16-vol1-part314.pdf)
- [EU GDPR, Articles 3 and 32](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [NIS2 Directive, EU 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)
- [EU Implementing Regulation 2024/2690, Annex 6.5](https://eur-lex.europa.eu/eli/reg_impl/2024/2690/oj)
- [ICO UK GDPR security outcomes guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/security/a-guide-to-data-security/security-outcomes)
- [UK Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/contents)
- [NHS DSP Toolkit independent assessment framework (edition-specific)](https://www.dsptoolkit.nhs.uk/Help/Attachment/852)
- [RBI 2023 IT Governance, Risk, Controls and Assurance Practices, section 26](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12562)
- [Brazil LGPD, Law 13.709/2018, Article 46 (Portuguese)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- [NIST SP 800-115 technical testing guide](https://csrc.nist.gov/pubs/sp/800/115/final)

## Actual lesson status

Learner supplied Section 5/21. No HTB question or mandatory lab was present. 10 available section XP; earned XP and platform completion are unverified. All examples fictional; no real compliance assessment, live network activity, project deployment or paid tool.

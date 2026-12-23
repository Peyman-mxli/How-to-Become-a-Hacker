# MOVEit case study and continuous assurance

[Classroom](README.md)

CISA and FBI documented the 2023 exploitation of CVE-2023-34362, a SQL injection flaw in MOVEit Transfer, in joint advisory AA23-158A. The incident involved unauthorized access and data theft through managed file-transfer infrastructure. This defensive case illustrates why a critical business integration can be an important asset even when it is not a company's principal application.

## Defensive questions

- Does the asset inventory include managed file transfer and internet-facing services?
- Who owns third-party dependencies, tracks applicable advisories and deploys mitigations?
- Can logs and monitoring reveal unexpected transfer activity?
- Is access segmented and limited to the required data?
- Does the response plan address vendors, data exposure, recovery and communications?

Do not infer that a prior pentest necessarily would have found an unknown flaw. Test coverage, source access and available knowledge matter. No reproduction of the historical exploitation is needed. This lesson's proposed practices are examples, not observed actions by a specific affected organization.

## Assurance cycle

Define a scope; assess; fix; validate; monitor for drift; repeat after relevant changes. Preventive work (secure development, dependency tracking, configuration, least privilege) complements detection and response (logging, triage and recovery). A retest can close a specific issue while a broader security assessment tests for regressions and new attack surface.

For regulated environments, identify actual applicability and the current version of the standard. PCI DSS has penetration-testing provisions for applicable payment environments; the organization's obligations are not automatically identical to those of every software team. The PCI SSC FAQ explains why significant changes must be evaluated in context.

References: [CISA/FBI AA23-158A](https://www.cisa.gov/sites/default/files/2023-06/aa23-158a-stopransomware-cl0p-ransomware-gang-exploits-moveit-vulnerability.pdf), [PCI SSC significant-change FAQ](https://www.pcisecuritystandards.org/faqs/1317/).

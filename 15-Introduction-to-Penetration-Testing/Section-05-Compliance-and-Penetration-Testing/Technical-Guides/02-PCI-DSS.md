# PCI DSS payment-environment testing

[Classroom](../README.md)

PCI DSS protects account data; its application is not geographically confined to the United States. Identify cardholder data environment (CDE), connected systems, security-impacting components and segmentation controls. Do not declare a hosted checkout out of scope solely because a third party processes payment. Obtain source data-flow diagrams, agreements and applicable SAQ/ROC determination from the compliance-accepting entity.

| Requirement (4.x) | Planning significance |
|---|---|
| 11.4.1 | Documented method, relevant networks/application layers and evidence |
| 11.4.2 / 11.4.3 | Applicable internal/external testing at least every 12 months and after significant infrastructure/application change |
| 11.4.4 | Correct exploitable issues based on risk and retest |
| 11.4.5 / 11.4.6 | If segmentation is used, verify effectiveness; service-provider requirements differ |

PCI SSC v4.0.1 is a limited revision without adding or deleting requirements. The linked v4.0 SAQ is historical supporting evidence; verify current edition and program eligibility before practical conclusions. Qualified independent testers may be internal or external when requirements permit; QSA and ASV roles are not interchangeable with the pentester. Vulnerability scanning does not replace penetration testing. Example: a network boundary moves after a last completed annual test; log a significant-change decision and plan scoped testing without waiting for the next annual date. A report is not itself an AOC or ROC. Verify explicit owner authority even if the assessment is required.

- [PCI SSC v4.0.1 revision](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1)
- [PCI DSS v4.0 SAQ D service providers (historical edition, requirements 11.4.2–11.4.4)](https://listings.pcisecuritystandards.org/documents/PCI-DSS-v4-0-SAQ-D-Service-Provider.pdf)
- [PCI SSC significant change FAQ 1317](https://www.pcisecuritystandards.org/faqs/1317/)
- [PCI SSC SAQ eligibility FAQ 1133](https://www.pcisecuritystandards.org/faqs/1133/)

## Knowledge check

Identify an applicable source, a control objective, evidence, a responsible owner and at least one limitation. [All primary references](../../05-Compliance-and-Penetration-Testing.md#primary-references).

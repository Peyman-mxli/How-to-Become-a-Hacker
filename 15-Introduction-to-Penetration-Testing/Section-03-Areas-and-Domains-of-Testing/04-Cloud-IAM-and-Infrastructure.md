# Cloud infrastructure and identity

[Classroom](README.md)

Cloud resources include virtual machines, containers, managed databases, object storage and networking. Infrastructure-as-a-Service provides virtual infrastructure; Platform-as-a-Service provides managed runtimes/services; Software-as-a-Service provides an application. The division of provider/customer responsibilities varies by service and agreement. Provider security of underlying facilities is not evidence that customer resource policies are safe.

## Policy elements
Principal (actor), action, resource, conditions and effect are common concepts, although syntax and evaluation differ by provider. Least privilege means grant only the access necessary for an approved task. IAM evaluates permissions; network security groups/firewalls constrain traffic; storage policies and application authorization may impose additional rules. An encryption setting does not replace access control.

| Asset | Owner-approved evidence |
|---|---|
| IAM roles | Sanitized assignments, conditions, permission rationale |
| VM/workload | Image/build, update responsibility, approved network flows |
| Storage | Object/container permissions, public-access policy, logging |
| Container | Image provenance, runtime identity, configuration and isolation |
| Monitoring | Audit source, retention, ownership and investigation process |

Fictional example: student portal exports to a private storage service. A mock application identity is permitted to write a defined export area, not administer every resource. Review fictitious policy matrix and ensure storage is not exposed to unauthorized readers. Provider terminology is not interchangeable (AWS IAM, Azure RBAC, Google Cloud IAM each have their own semantics). Do not test provider control planes, other tenants or production without explicit scope and applicable provider policy. Local hypothetical configurations cost nothing.

References: [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/security.html), [Azure responsibilities](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), [Google shared responsibility and shared fate](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate).

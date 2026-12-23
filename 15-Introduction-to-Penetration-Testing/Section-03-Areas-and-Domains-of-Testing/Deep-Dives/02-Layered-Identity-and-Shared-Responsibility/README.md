# Layered identity and customer/provider boundaries

[Deep dives](../README.md)

Network reachability, TLS peer trust, session identity, resource authorization and cloud workload IAM are different decisions. A valid TLS certificate does not grant read access, and a private subnet does not automatically make every user trusted. In an imagined portal, the client reaches an API via HTTPS; the API checks user/role and calls a storage service using a workload identity. The application should enforce actor-resource policy and the workload identity needs least privilege.

Cloud ownership varies across IaaS, PaaS and SaaS, and specific provider services. Provider-controlled hardware and hypervisor are not customer-scope targets; customer permissions, data and configuration require review. Consult [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/security.html), [Azure responsibility model](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility) and [Google Cloud responsibility](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate). Use fictional examples; no account is needed.

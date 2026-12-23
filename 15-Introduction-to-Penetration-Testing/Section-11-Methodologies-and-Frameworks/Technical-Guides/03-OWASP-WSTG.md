# OWASP WSTG: web assessment catalog

[Classroom](../README.md)

OWASP Web Security Testing Guide (WSTG) is an application-focused testing resource. The four introductory categories from the supplied lesson are not an exhaustive lifecycle. Checked against the versioned v4.2 guide and its API chapter:

| Category | Example question |
|---|---|
| Information Gathering | What authorized interfaces and data flows exist? |
| Configuration and Deployment | Are security settings appropriate? |
| Identity Management | Are account creation and role assignments controlled? |
| Authentication | Is identity verified through appropriate controls? |
| Authorization | Are permitted actions enforced per resource? |
| Session Management | Are session lifetimes and attributes appropriate? |
| Input Validation | Are untrusted inputs processed safely? |
| Error Handling | Are errors safe and useful without leaking unnecessary data? |
| Weak Cryptography | Are algorithms, keys and transport settings appropriate? |
| Business Logic | Are intended process and workflow constraints enforced? |
| Client-side Testing | Are browser-side trust boundaries and rendering safe? |
| API Testing | Are interfaces, including GraphQL in this versioned chapter, reviewed as applicable? |

Example: a synthetic course portal has separate roles for learners and instructors. A design review identifies expected access policy, a documented candidate and permitted validation criteria. Authentication and authorization are distinct. Use WSTG scenario IDs and pin the version in the report because categories, references and scenarios may evolve. WSTG is not identical to OWASP Top 10 or ASVS: a test catalog, awareness list and verification requirements serve different purposes. See [WSTG v4.2](https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/) and [v4.2 API chapter](https://wstg.owasp.org/v42/4-Web_Application_Security_Testing/12-API_Testing/).

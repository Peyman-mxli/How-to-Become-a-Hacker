# Three-tier web architecture and trust boundaries

[Classroom](../README.md)

A web application can distribute responsibilities across browser-facing presentation, backend business logic and persistent data. Tiers are logical responsibilities; they do not require three physical hosts. A reverse proxy, API gateway, cache or identity provider may introduce additional boundaries.

| Layer | Typical technology | Security responsibility |
|---|---|---|
| Presentation | HTML, CSS, JavaScript | Render content, collect input; never trust browser validation alone |
| Application | PHP, Python/Flask, Java, Node.js | Enforce authentication, authorization, input rules and business logic |
| Database | SQL (PostgreSQL, MySQL), NoSQL (document stores) | Consistent data operations, least-privilege service identities |

A fictional university portal accepts a search request, checks the requesting role, queries synthetic data and returns only permitted fields. The browser cannot be the final authority. HTTPS protects the channel, not the correctness of application rules. NoSQL does not eliminate injection: structured query/operator construction still needs validation and secure drivers. Architecture diagrams should show data flows, identities, boundaries, assumptions and excluded external systems. Review [Module 04](../../../04-Web-Requests/README.md) and [Module 05](../../../05-Introduction-to-Web-Applications/README.md).

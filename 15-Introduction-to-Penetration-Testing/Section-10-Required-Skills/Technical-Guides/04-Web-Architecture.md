# Web technologies from browser to database

[Classroom](../README.md)

HTML supplies structure, CSS presentation, JavaScript browser logic and interaction. Backend applications in PHP, Python, Node.js and other stacks handle requests and business rules. Databases store application records. A reverse proxy may terminate TLS. An API can expose the same underlying business objects as a web interface; authorization must be enforced server-side for each relevant action.

| Layer | Example responsibility | Security concern |
|---|---|---|
| Browser | Rendering and cookies | Unsafe rendering, session attributes |
| HTTP | Method, path, response status | Cache or redirect mistakes |
| Application | Identity and business logic | Missing object authorization |
| Data | Queries and persistence | Injection, overprivileged service identity |

Authentication verifies identity; authorization determines allowed actions. A cookie can carry a session identifier rather than the password itself. Secure, HttpOnly and SameSite constrain different browser behaviors; none replaces server-side access checks or all CSRF defenses. A fictional student portal should permit a learner to view only authorized records. Review synthetic designs and regression tests, not production accounts or databases.

Use [MDN HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) and [OWASP WSTG](https://wstg.owasp.org/) to learn protocol and test objectives. Record the WSTG edition for scenario-specific references.

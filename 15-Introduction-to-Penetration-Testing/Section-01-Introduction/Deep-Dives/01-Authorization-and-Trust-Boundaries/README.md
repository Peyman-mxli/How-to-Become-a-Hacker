# Authorization and trust boundaries

[Deep dives](../README.md)

Authorization is a decision about an actor, action, resource and context. A test engagement also authorizes a specific tester, target, technique, time and data-handling method. These are distinct kinds of authorization. A tester can be permitted to demonstrate a policy failure without being allowed to read every affected record. A login authenticates identity; it does not automatically establish object ownership. A lateral-movement hypothesis says one trust boundary might influence another; it is not evidence of expanded access.

Fictional boundary: application A consumes an external API. A's owner can approve testing A's code, but not necessarily active testing of that API. A safe alternative uses an owner-provided mock to validate expected integration behavior. Keep the service dependency on the asset inventory and flag the limit in the report. Treat scope change as approvals, not technical discovery.

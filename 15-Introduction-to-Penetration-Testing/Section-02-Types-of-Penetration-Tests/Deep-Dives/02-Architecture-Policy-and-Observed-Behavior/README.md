# Architecture, policy and observed behavior

[Deep dives](../README.md)

A design describes intended trust boundaries; configuration describes how system settings declare controls; runtime evidence describes how a specific version actually behaved. Any can be stale or incomplete. Source review may find authorization logic but not prove which revision is deployed. A limited role test may show unexpected access but not the responsible code path. Combine them using matching build, context and policy; distinguish candidate and confirmed behavior.

Three fictional cases: intended guest isolation, approved config rule appears inconsistent, no runtime observation. Result: candidate policy mismatch, not a proven path. Second, approved simulated role comparison disagrees with intended policy; record only the simulated mismatch. Third, code review reveals query parameters are bound to a prepared statement, a useful design control but not exhaustive proof of all data access. Regression planning should test permitted and denied cases with seeded data.

See [OWASP WSTG](https://wstg.owasp.org/stable/2-Introduction/).

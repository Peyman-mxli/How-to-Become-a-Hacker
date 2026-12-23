# Foundations and assessment types

[Classroom](README.md)

A threat is a circumstance or actor capable of causing harm. A vulnerability is a weakness; an exposure makes an asset reachable or visible; exploitability is whether conditions permit the weakness to be exercised. Risk depends on likelihood and consequences in a specific organization. An exploit is a means of taking advantage of a weakness; the authorized assessment need only validate the agreed security proposition, not reproduce maximum harm.

Consider a fictional records portal: an outdated component is reported by inventory. That is a candidate vulnerability. Checking the installed build and security advisory may refute it because the distribution backported a fix. If the weakness exists, the owner defines a safe verification procedure. A confirmed finding has scope, preconditions, observed facts and the business consequence. A negative result is limited to the path tested.

| Approach | Strength | Blind spot |
|---|---|---|
| Automated scan | Repeatable broad coverage | Logic and contextual access issues |
| Manual review | Design and authorization reasoning | Limited throughput; reviewer bias |
| Controlled validation | Demonstrates actual impact | Restricted by time, scope and safety |
| Source review | Can inspect branch logic and trust boundaries | Deployed behavior may differ |
| Defensive exercise | Measures visibility and analyst handling | Not a complete application review |

Start with the objectives rather than a favorite tool. A baseline inventory or architecture diagram is often more valuable than indiscriminate scanning. A security assessment can include many techniques; a pentest specifically tests how weaknesses might be used within agreed constraints. The absence of reported vulnerabilities does not imply the absence of weaknesses.

**Terminology:** black-box testing means limited prior information, gray-box means partial context, white-box means substantial internal knowledge. These labels describe starting knowledge, not permission level.

**Practice:** classify these findings: a scan banner claims an old version (candidate); dependency manifest and vendor statement show an affected build (stronger evidence); a permitted dummy-user access policy test verifies an unwanted response (validated finding). Explain what remains uncertain in each case.

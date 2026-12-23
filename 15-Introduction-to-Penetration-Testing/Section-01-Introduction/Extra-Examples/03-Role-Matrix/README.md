# Role matrix for a fictional portal

[Examples](../README.md)

Design an isolated teaching-only matrix. A and B are fictional student users. The intended rule is own-record read allowed, other-record read denied; instructor C may read group A only. No real user identifiers or school data.

| Actor | Dummy record | Expected | Simulated observed |
|---|---|---|---|
| A | A | Allow | Allow |
| A | B | Deny | Allow |
| B | A | Deny | Deny |
| C | Group B | Deny | Deny |

**Procedure:** identify mismatch row two; write a potential cross-account confidentiality impact, only in the simulated result. Propose server-side policy and regression checks. **Validation:** compare all four cases after a hypothetical fix, including valid reads. **Expected:** three matching rows initially, one failing; after simulated fix four matching. This is not evidence about UniTrack or any remote system. Cleanup: no system changes.

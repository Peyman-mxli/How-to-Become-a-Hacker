# Compare roles with a seeded test matrix

[Examples](../README.md)

**Prerequisites:** this fictional dataset; no actual account. A teacher role has group A only. Matrix: A read A = expected allow, simulated allow; A read B = deny, simulated allow; B read A = deny, simulated deny; administrative test case not observed. Separate expected policy from synthetic observation. **Procedure:** identify one observed mismatch, two matches and one unmeasured. Draft a finding limited to the assumed case; root cause unknown; propose server-side resource policy review and legitimate-access regression check. **Validation:** a future approved test could check A's access to A and B; no test is actually performed. **Troubleshooting:** absence of a log is not an observed deny. **Cleanup:** no real data or environment changes.

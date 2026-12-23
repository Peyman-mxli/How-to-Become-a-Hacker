# Scope boundary decisions

[Examples](../README.md)

A fictional school portal's approved assessment covers isolated staging and seeded users A and B, excludes production and third-party services, and ends at 16:00 UTC. The staging application displays a link pointing to production. A second subdomain is discovered in the architecture document.

**Procedure:** list in-scope assets and exclusions; classify each proposed action. Opening staging with a seeded user is in scope; testing a production link and scanning the new subdomain are not covered; if ownership is unclear, ask for written confirmation. Stop at the time limit.

**Expected record:** scope decision SD-001, staging permitted; SD-002 production excluded; SD-003 unclear subdomain pending. Document all without issuing requests. **Mistake:** treating DNS similarity or the presence of a hyperlink as authorization. **Cleanup:** discard fictional records.

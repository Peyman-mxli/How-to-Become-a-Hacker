# Network segmentation policy

[Examples](../README.md)

**Prerequisites:** fictional network diagram with guest, staff and application zones. Expected guest-to-admin deny; staff-to-approved-app allow; admin-zone-to-data only by role. Simulated results: deny, allow, unknown. **Procedure:** classify two matches and one unmeasured; write the evidence needed for unknown. No real traffic or scanning. **Expected:** segmentation controls and app authorization remain separate; a third unobserved flow is not passed. **Troubleshoot:** distinguish a missing route from a policy decision. **Cleanup:** notes contain invented data only.

# Incident escalation and client communications

[Classroom index](../README.md)

Establish an approved secure channel before testing: primary technical contact, alternate, emergency escalation and update cadence. A regular status report contains scope ID, completed vs planned work, blockers, observed issues, changes and next decisions. A critical alert carries immediate observed facts, impact uncertainty, affected approved asset, UTC time, activity ID and proposed containment; avoid speculation.
 
If latency exceeds a pre-agreed threshold, stop the causative activity. An authorized owner coordinates mitigation; do not execute unrelated remediation without permission. Record when activity halted, who was notified, acknowledgement, and owner-approved restart conditions. Preserve activity logs even when embarrassing. An incident report need not assert causality until evidence establishes it.

Example: at a fictional 14:02 UTC an approved test coincides with a dashboard delay. Report the observation, halt the test and correlate service metrics with the owner. Do not claim the test caused the delay or resume simply because latency recovered.

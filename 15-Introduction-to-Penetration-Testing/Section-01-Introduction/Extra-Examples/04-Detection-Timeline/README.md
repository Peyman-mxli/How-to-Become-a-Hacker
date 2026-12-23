# An agreed detection and response timeline

[Examples](../README.md)

Use fictitious UTC timestamps from an approved test exercise: synthetic event 10:00:00, collector 10:00:05, alert 10:00:12, triage 10:02:12, closure 10:05:00.

**Calculate:** event-to-alert 12 s, alert-to-triage 120 s, event-to-closure 300 s. Check timestamp order and use the same synchronized time basis. Compare to hypothetical target: event-to-alert ≤30 s; alert-to-triage ≤180 s; both pass this single scenario. That is a measurement from a fictional test, not a claim about real monitoring or mean response time. If an event is missing, label that stage unmeasured; do not substitute zero. Cleanup: no live incident or log changes.

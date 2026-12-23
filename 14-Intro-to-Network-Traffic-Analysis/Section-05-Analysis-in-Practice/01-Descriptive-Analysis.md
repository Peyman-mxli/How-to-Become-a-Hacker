# Descriptive analysis and scope

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## Mechanism
Translate a vague complaint into a falsifiable question before acquisition. Define affected assets, network boundary, time zone, protocol, direction, business owner, authorized observer and retention. A historical 48-hour interval plus two prospective hours spans 50 hours; historic records and future capture are distinct sources. Normalize timestamps to UTC and record clock offsets. Use half-open intervals [start,end) to avoid duplicate boundary events.

## Original case
A helpdesk sees unexpected downloads from a training server. Investigate 192.0.2.0/24 clients, 198.51.100.20 server, 14:00–16:00 UTC; look for /training-note.txt. Establish whether downloads occurred, not whether a machine is infected. Inventory maps IPs to roles; DHCP and NAT mean identities can change. Record expected software deployment windows and approved file servers.

## Optional exercise
Write a ticket with an issue, authorized scope, UTC range, available data and two alternative explanations. Mark unavailable evidence explicitly. Self-check: if you find an unexpected filename, can you conclude execution? No: network observations do not establish process activity.

## Source
[NIST incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

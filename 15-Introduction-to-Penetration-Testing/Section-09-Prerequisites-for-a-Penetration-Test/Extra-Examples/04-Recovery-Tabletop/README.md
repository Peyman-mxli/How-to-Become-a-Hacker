# Backup and recovery evidence

[Example index](../README.md) | [Classroom](../../README.md)

A fictional backup dashboard shows success at 12:45, incident time is 13:00, RPO target is 30 min, RTO target is 60 min. An isolated recovery rehearsal takes 48 min.

Arithmetic: 13:00 − 12:45 = 15 min; 15 ≤ 30; 48 ≤ 60. Both illustrative objectives are met if the backup is actually usable and the rehearsal represents relevant dependencies. If the rehearsal was only estimated, mark recovery evidence pending despite good arithmetic. No actual restore is requested.

**Learning check:** name the missing evidence, the responsible role and the next non-invasive action. This scenario is fictional; do not treat it as an executed lab.

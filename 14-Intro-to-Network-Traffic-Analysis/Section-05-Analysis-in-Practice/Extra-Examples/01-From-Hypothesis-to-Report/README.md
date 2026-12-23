# Worked example — Write a defensible investigation note

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Fictional case
An authorized packet view shows a client request /update.txt at 10:00 UTC, response not visible. Independent flow logs show the same endpoint pair recurring at 10:05:00 and 10:10:02. Header/body capture incomplete.

## Work through the four modes
Descriptive: record what, who, sensor and UTC range. Diagnostic: request observed; check response records and endpoint logs to distinguish ordinary software update from unexpected traffic. Predictive: gaps 300 and 302 seconds, mean 301; insufficient data for a confident forecast. Prescriptive: assign a reviewer to verify process and destination, preserve evidence, and define future monitoring if authorized. No isolation based merely on filename.

## Independent exercise
Run the classroom's [fictional case CSV analyzer](../../README.md) as documented and compare its actual fixture intervals to its own expected output. Keep observations from this made-up case separate. Write an executive summary containing one observed fact, one inference, one unknown and one approved next action. [NIST response guidance](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

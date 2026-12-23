# Evidence notes, correlation and reporting

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## Evidence record
Record UTC timestamps, sensor identity, original capture SHA-256, filename, original frame number, direction, source and destination, protocol, stream/flow ID, observed indicator, alternative explanations and analyst confidence. Number frames within the original capture: filtered exports may renumber frames. Keep raw material private and link reports to stable evidence IDs.

## Correlation
Zeek connection, HTTP and file logs can share identifiers; check schema, originator and responder semantics and missed bytes. Firewall allow/deny proves policy event, not execution. Endpoint process ancestry and hash can strengthen a transfer claim. Verify asset mappings at event time and document any clock drift. Distinguish facts, inference and unknowns.

## Example report
Observed: fictional host .10 requested /training-note.txt and response status was 200. Unknown: whether full bytes arrived or an endpoint wrote the file. Recommendation: check endpoint file telemetry and known software distribution. Avoid labeling a host compromised based only on the filename.

## Optional exercise
Create a fictional evidence table with three rows and a two-sentence executive summary. Ask a second reviewer to trace the conclusion back to evidence and challenge assumptions. [Zeek files log](https://docs.zeek.org/en/current/reference/logs/files.html) · [NIST](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

# Baselines, role-aware flows and quantitative triage

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

A baseline is a time-bounded description of expected traffic, not a permanent allowlist. Group observed flows by sensor, time-of-day, weekday, host roles, protocol and destination service. Capture comparable windows repeatedly; record maintenance, backups and software releases. Track bytes, packets, connections, destination fan-out, time-to-response, failures and new peers. Establish expected ranges (median, percentiles or robust spread) from enough representative windows; do not train blindly on an already-compromised network.

The supplied fictional CSVs contain summarized directional observations, not PCAP packets. Each has the same 60-second comparison-window cohort. The script uses an explicit key (source, destination, transport, destination port), aggregates duplicates and compares current byte counts with a single illustrative reference window. This demonstration is deliberately simpler than a production baseline.

```bash
python3 compare_flows.py baseline.csv observed.csv --ratio 3 --min-bytes 1000
```
`--ratio` is the multiple of baseline (3 means current bytes at least triple); `--min-bytes` is a minimum current byte count for ratio findings, not for novel-flow findings. New flows must not be divided by zero; zero reference bytes are handled separately. Absence from the toy baseline is not inherently unauthorized.

### Top talkers

Inspect sending bytes separately from receiving bytes. Compare equal duration, direction, sensor coverage and units. A scheduled backup can dominate volume legitimately; quiet beacon-like behavior can be significant even when byte volume is low. A service port such as 445 may be expected from a workstation to a file server but uncommon between two user workstations. Port 8080 can be an alternate web service, proxy or other application; a port is not identity.

### Optional exercise

Run the script without network or administrator privileges. Identify two novel workstation peer relationships and a high-volume known flow. Compare the result with input rows, then vary the ratio. Do not interpret a toy threshold as a universal detection rule.

References: [NIST behavior analysis](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf), [Wireshark endpoints](https://www.wireshark.org/docs/wsug_html_chunked/ChStatEndpoints.html), [Elastic flow statistics](https://www.elastic.co/docs/reference/beats/packetbeat/configuration-flows).

# Worked example — Decode then pipe summaries into text tools

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Goal
Distinguish raw capture bytes, decoded output and buffering. Use original synthetic mixed.pcap from the classroom; no external endpoints or secrets.

```bash
tcpdump -nn -r mixed.pcap 'tcp' | grep -F '8080'
```
- `tcpdump`: decoder; `-nn`: numeric names; `-r mixed.pcap`: input file; quoted tcp: BPF.
- `|`: shell connects stdout to stdin; diagnostics on stderr are not piped by default.
- `grep -F '8080'`: literal text pattern. In this particular fixture five decoded TCP records should mention port 8080, but text can match unrelated fields. For port matching prefer BPF.

For real-time use line buffering with lowercase L option (typed as `-l`): `tcpdump -l -nn -r mixed.pcap 'tcp' | grep -F '8080'`. It requests promptly flushed output, not a special pipe operator. Offline playback may finish so quickly that latency difference is not noticeable. `-U` packet buffering differs. Binary output from a pcap writer cannot be reliably analyzed as text. `grep -c` counts matching lines, not packets when output is multiline. No actual analyzer execution is claimed here.

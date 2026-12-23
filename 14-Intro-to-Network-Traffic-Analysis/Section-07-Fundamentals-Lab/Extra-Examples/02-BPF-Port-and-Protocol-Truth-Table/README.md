# Worked example — Work through packet selection by direction

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Fixture and prerequisites
Use [generate_mixed_pcap.py](../../generate_mixed_pcap.py) and [verify_mixed_pcap.py](../../verify_mixed_pcap.py), Python standard library, and tcpdump for actual BPF tests. No network calls. Generate a new mixed.pcap and first run the independent verifier.

| Expression | Expected matching frames | Reason |
|---|---:|---|
| tcp | 5 | Five transport records |
| udp | 2 | Two datagrams |
| icmp | 2 | Two echo events |
| tcp port 8080 | 5 | Either field |
| tcp src port 8080 | 2 | Server-to-client |
| tcp dst port 8080 | 3 | Client-to-server |
| not udp | 7 | All non-UDP records |
| tcp dst port 9000 | 0 | 9000 belongs to UDP here |

## Run and verify
```bash
python3 generate_mixed_pcap.py mixed.pcap
python3 verify_mixed_pcap.py mixed.pcap
tcpdump -nn -r mixed.pcap 'tcp dst port 8080'
```
Swap the quoted expression with each table row. -nn numeric display; -r reads; BPF selection operates on decoded packet fields. The counts are independently derived from fixture structure and are not actual analyzer output unless run. A zero result can be valid. For a count of displayed one-line summaries pipe through wc -l without verbose/hex switches, but be aware wrapped/multiline output differs. Preserve the file.

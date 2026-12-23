# Bidirectional host filter reasoning

[Examples index](../README.md)

Use the Section 9 fictional PCAP: 192.0.2.10 participates in all 17 records. When analyzing it offline, compare BPF intent `host 192.0.2.10` with display filter `ip.addr == 192.0.2.10`, then `ip.src == 192.0.2.10` and `ip.dst == 192.0.2.10`. Expected 17 bidirectional, 10 outbound (three DNS queries, two outbound frames of aborted attempt, five outbound complete-flow frames), seven inbound. Check original capture bytes and verify actual decoder results. Do not apply the documentation IP to live captures. A host filter does not restrict a specific program. For live only set the actual approved address before Start; no external traffic is required for this offline exercise.

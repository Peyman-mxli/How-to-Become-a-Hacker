# Worked example — Read tcpdump output line by line

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Fictional decoded record
```text
12:00:00.004000 IP 192.0.2.10.53000 > 198.51.100.20.8080: Flags [P.], seq 100001:100006, ack 900001, win 4096, length 5
```
Time: observation timestamp. IP: IPv4 header. Endpoint notation: IP.port; > indicates direction. P and dot indicate PSH/ACK. Sequence range includes five bytes [100001,100006). ACK refers to the peer's next expected byte. win is header value; scaling may alter effective window. length is TCP payload size, not entire frame. Port 8080 does not prove HTTP.

## Reproduce safely
Use the exact [five-frame generator](../../generate_training_pcap.py) in an empty private folder, then run `python3 generate_training_pcap.py training.pcap` and `tcpdump -nnS -r training.pcap`. Expect five frames, with the fourth carrying HELLO and peer ACK 100006. Display details and timestamps can differ by build and time zone. Use `tcpdump -nnX -r training.pcap` to see hex/ASCII. No real network access; remove only disposable generated capture. [Tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)

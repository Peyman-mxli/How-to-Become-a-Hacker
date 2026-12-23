# Name resolution and packet summaries

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## Numeric output
`tcpdump -nn -r training.pcap` reads a local file and requests numeric address and service output. The course distinguishes -n hostname from -nn host and service names. Some current manuals/documentation describe -n broadly as disabling address conversions including ports; use -nn for unambiguous numeric output across common builds. Name resolution can create extra DNS traffic during live capture; numeric display reduces ambiguity. Port 443 is not proof of HTTPS; decode the protocol and obtain context.

## Dissect a fictional record
`12:00:00.100000 IP 192.0.2.10.53000 > 198.51.100.20.8080: Flags [S], seq 100000, win 4096, length 0`.
Time is local-format by default; IP means IPv4; source and destination include ports; > is direction; S is SYN, seq is sequence number, win is advertised window, length 0 is TCP payload, not frame size. `-tt` shows epoch seconds, `-tttt` includes date and clock time. -q shortens printed protocol information.

## Optional exercise
Read the same fixture twice, with numeric flags and then with -q. Compare summaries and note the unchanged packet bytes. A timestamp on a packet is an observation at the sensor, not necessarily the event time at the remote host. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)

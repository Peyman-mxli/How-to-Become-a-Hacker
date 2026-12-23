# Capture files, limits and evidence integrity

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## PCAP file format and operations
-w writes binary capture records to a named file, rather than redirecting decoded text. -r reads a stored capture. -v/-X alter display, not saved raw bytes. Modern versions may support --print with -w; inspect help. Capture length and original length can differ after truncation; pcapng and classic PCAP have different metadata structures. Use a dedicated private evidence directory and avoid overwriting existing files.

```bash
umask 077
sudo tcpdump -i lo -c 4 -w ./owned-loopback.pcap 'icmp'
tcpdump -nn -r ./owned-loopback.pcap
sha256sum ./owned-loopback.pcap
```
Only run live capture in your authorized personal training environment. umask controls new files' permission mask but privilege dropping or filesystem policy can affect ownership; verify. Prefer the offline training fixture. sha256sum fingerprints the exact bytes. Capture counters include captured, received by filter, and kernel dropped; received-by-filter semantics vary by platform; zero kernel drops does not prove full visibility.

## Capacity
At 10 Mb/s average, 60 seconds represents ~75 MB of wire-rate bytes before capture overhead and filters. Limit -c, -s, approved duration and rotation options (-C size in decimal megabytes with -W count; check version). Never use indefinite capture by default. Validate disk capacity and retention. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)

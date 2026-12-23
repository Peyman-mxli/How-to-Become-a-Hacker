# Capture capacity, storage and evidence quality

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

A capture device must process both aggregate bandwidth and packets per second. One gigabit per second carried continuously equals 125 MB/s in decimal units before capture/storage details. Approximate bytes = average observed bits per second / 8 × seconds. At 100 Mb/s for 600 seconds, wire-rate arithmetic yields 7.5 GB (about 6.98 GiB). File size differs due to capture headers, snaplen, L2 overhead, timestamp records, compression, dropped frames and traffic patterns. A 1 Gb/s full-duplex link can offer up to 2 Gb/s across both directions.

### Read-only checks

```bash
df -h .
free -h
ip -s link
command -v capinfos
capinfos approved.pcap
```
`df -h` shows human-readable filesystem capacity, `free -h` memory statistics, `ip -s link` interface counters, and `capinfos` capture metadata. Counters can reset or refer to unrelated traffic. Keep spare disk capacity and monitor write rate and lost packets.

### Bounded capture plan (not a required task)

For an approved isolated interface only, use `tcpdump -i lo -nn -s 128 -c 100 -w local-lab.pcap 'tcp port 8000'` under authorized capture privileges; avoid overwriting files. `-i lo` chooses loopback, `-s 128` limits recorded bytes per packet (may truncate protocol data and still contain secrets), `-c 100` ends at 100 matching packets, and `-w` saves a capture. A count limit does not guarantee a wall-clock limit; stop at the authorized end time. `-C 25 -W 4` can maintain a rotating set of roughly four 25-million-byte files; rotation may overwrite oldest files so never use it for an unpreserved evidence original. Read installed manual for behavior.

### Optional exercise

Compare 25, 100 and 500 Mb/s at 15 minutes using the interactive storage calculator. Explain why packet loss or truncation can reduce observed file size while damaging confidence. Preserve the fictional data and remove only your disposable calculation output.

References: [tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html), [capture options](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html).

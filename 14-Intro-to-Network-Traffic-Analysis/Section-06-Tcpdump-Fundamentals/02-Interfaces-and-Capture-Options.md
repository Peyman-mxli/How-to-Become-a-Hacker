# Interfaces, bounded capture and filtering

[Classroom](README.md) | [Core lesson](../06-Tcpdump-Fundamentals.md)

## Interfaces
`tcpdump -D` enumerates capture devices; sudo may expose additional interfaces. `ip link show` lists Linux interfaces, not necessarily all libpcap sources. eth0 is an example, lo is loopback, any is a Linux pseudo-device; Bluetooth, NFLOG, NFQUEUE and D-Bus sources are platform/permission dependent. Interface names and capture link types differ. Choose a verified authorized interface for capture, not a guessed NIC.

## Bounded local example
```bash
sudo tcpdump -i lo -nn -c 4 -s 96 'icmp'
```
-i selects loopback, -nn requests numeric names, -c 4 stops after four matching packets (or interruption), -s 96 limits captured bytes per packet, quoted icmp is a BPF protocol expression. This is a training-only capture; in another terminal send `ping -c 2 127.0.0.1` to your own loopback if authorized. -c does not imply a timeout, so Ctrl+C if stalled. Snapshot length limits evidence and may truncate payload. -s 0 selects tcpdump's maximum/default snapshot length for the installed version, not literally zero bytes.

## Troubleshooting
No packets: verify interface and generate only local traffic. Permission error: use approved permissions, not blanket chmod/setuid. 'any' may report cooked headers; don't assume an Ethernet MAC header. For offline equivalents use the classroom fixture.

[Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [BPF](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)

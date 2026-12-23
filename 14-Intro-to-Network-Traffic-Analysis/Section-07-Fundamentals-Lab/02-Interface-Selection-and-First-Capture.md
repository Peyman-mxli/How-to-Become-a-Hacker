# Capture interface selection and bounded observation

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Mechanism
`sudo tcpdump -D` enumerates libpcap capture devices. Linux ip link shows OS interfaces, but the libpcap list may include pseudo-devices. Review names, state, and authorization. lo observes local loopback; eth0 may be virtual or physical; any can include multiple interfaces and uses cooked headers. Promiscuous mode cannot force switched traffic to reach the collector.

## Safe first capture
Use two terminals in the same owned Linux instance. Terminal A: `sudo timeout -s INT 20 tcpdump -i lo -nn -c 4 'icmp and host 127.0.0.1'`. Terminal B: `ping -c 2 127.0.0.1` after the listener starts. sudo requests privilege, timeout sends an interrupt after 20 seconds, -i selects lo, -nn requests numeric output, -c 4 stops after four matches; the quoted BPF restricts local IPv4 ICMP. Expected echo requests/replies; exact count can vary if timing or capture behavior differs. Do not wait indefinitely. Ctrl+C if necessary. GNU timeout may return 124 if the timer actually expired; that is not by itself a capture failure. No traffic leaves loopback. For the course's network-segment objective use a separate authorized interface and approved traffic source; this local exercise does not simulate broadcast visibility. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [Filter grammar](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)

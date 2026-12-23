# Display filter negation and field presence

[Examples index](../README.md)

```bash
tshark -n -r training.pcap -Y 'tcp.port == 80' -T fields -e frame.number
tshark -n -r training.pcap -Y 'not (tcp.port == 80)' -T fields -e frame.number
tshark -n -r training.pcap -Y 'tcp and not (tcp.port == 80)' -T fields -e frame.number
tshark -n -r training.pcap -Y 'dns or http' -T fields -e frame.number
```
Expected on the original fixture: 11 TCP/80 matches; six nonmatching DNS records; zero TCP records other than TCP/80; ten combined DNS or decoded HTTP records (six DNS + four HTTP if decoded normally). Modern `tcp.port != 80` does not include packets lacking the TCP port field and has older-version differences. Use explicit protocol presence/whole-expression negation. A valid zero result can be correct, not a reason to broaden beyond authorization. Do not confuse a display filter with data deletion.

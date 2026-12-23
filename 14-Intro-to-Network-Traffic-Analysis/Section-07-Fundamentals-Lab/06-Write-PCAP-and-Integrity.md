# Capture file creation, permissions and integrity

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Data lifecycle
A PCAP is a binary capture file, not textual terminal output. The writer records captured frames with timestamps, link type, captured/original lengths. Plan scope and count, create a new private directory, avoid overwriting prior evidence, and verify available storage. A maximum packet count is not a time limit; use an interrupt timer or manual stop. Avoid live production monitoring for this exercise.

## Safe local lab
```bash
mkdir -m 700 lab-captures
sudo timeout -s INT 20 tcpdump -i lo -nn -c 4 -w lab-captures/loopback.pcap 'icmp and host 127.0.0.1'
```
Run the mkdir only for a new directory, confirm file does not exist, and generate two local pings from another terminal once listening. Use a fresh path if repeating. -w creates binary output, count restricts matching packets, filter restricts scope. On Linux privilege drop can affect ability to open paths; use a private location accessible to the approved capture user rather than chmod 777. Tcpdump's reported dropped packets are not a complete measure of network visibility. Verify size and digest using stat and sha256sum. Record expected versus observed; preserve real data privately. [Manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html)

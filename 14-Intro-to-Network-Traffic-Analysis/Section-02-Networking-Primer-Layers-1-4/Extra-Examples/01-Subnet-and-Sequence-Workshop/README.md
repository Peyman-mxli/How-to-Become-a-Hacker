# Worked example — Subnetting and TCP sequence workshop

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## CIDR case
Find the subnet of 192.0.2.142/27. Subnet size 2^5=32; the address is in 128–159. Network .128, broadcast .159, conventional usable .129–.158. If destination 192.0.2.190 is in 160–191, it is off-subnet; the frame goes to the local next-hop MAC, with remote destination IP unchanged absent translation.

## TCP case
Client SYN seq=3000; server SYN/ACK seq=8000 ack=3001; client ACK seq=3001 ack=8001. Client transmits 18 bytes at 3001; server ACK=3019. SYN consumes one sequence position. No FIN is present in this example.

## Practice
On the [classroom page](../../README.md), follow its fixture-generation instructions. Inspect a known TCP flow with `tcpdump -nnS -r your-owned-fixture.pcap 'tcp'`. -nn requests numeric display; -S absolute numbers; -r existing file; tcp selects TCP. Compare fixture values to its documentation, not to this fictional arithmetic. If no capture tool, hand-calculate changing the payload to 31 bytes (ACK 3032). [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293)

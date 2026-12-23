# Networking foundations

[Classroom](../README.md)

A tester reasons from application behavior down to transport, addressing and link-layer delivery. TCP provides a reliable byte stream; UDP carries datagrams without TCP's delivery guarantees. HTTP describes request/response semantics; HTTPS protects transport with TLS, but encryption does not establish correct application authorization. FTP typically separates control and data channels, whereas SFTP is a distinct protocol over SSH.

| Concept | Question to answer | Common mistake |
|---|---|---|
| DNS | What name resolution occurred? | Assuming an IP identifies a unique application |
| TCP/UDP | Is the transport connection-oriented? | Treating UDP timeouts as proof of closure |
| Routing | Which next hop is selected? | Confusing routing with permission |
| Segmentation | What flows should cross boundaries? | Assuming VLAN separation enforces every access policy |
| TLS | What does the encrypted channel protect? | Equating HTTPS with a secure application |

A fictional documentation address 192.0.2.36/27 belongs to 192.0.2.32 through 192.0.2.63 (32 address values). For ordinary IPv4 subnetting, .32 is the network and .63 broadcast. Exceptions exist, including /31 point-to-point links. No packets are necessary for this calculation. Learn to distinguish expected paths, observed traffic, and confirmed risk. Review [Module 07](../../../07-Introduction-to-Networking/README.md) and [Module 14](../../../14-Intro-to-Network-Traffic-Analysis/Module-Review-and-Completion.md); the latter has outstanding practical evidence.

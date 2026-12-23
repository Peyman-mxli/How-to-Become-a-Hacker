# Explained model answers — Fundamentals Lab

[Practice exam](Exam.md) | [Classroom](../README.md)

Each numbered answer explains the reasoning, rather than merely naming a term. Equivalent technically sound language is acceptable. Questions and model answers are original, with fictional scenarios; they are not restricted HTB questions.

## 1. Your approved WSL instance returns an executable path; what else should be checked before a live capture?

**Model answer:** Tool and libpcap version, available capture interfaces, appropriate permission and explicitly authorized scope. The path alone does not establish capture access.

## 2. Explain the purpose of a duration limit in addition to a packet count in a quiet lab.

**Model answer:** The count limit may never be reached. A duration limit stops the listener even if no packets match, preventing an indefinite wait; handle timeout status separately.

## 3. The mixed fixture contains five TCP, two ICMP and two UDP packets. What counts should an all-protocol view and a TCP-only view produce?

**Model answer:** Nine and five respectively. This is a fixture-derived expectation; verify with an actual decoder where installed. The stored file remains unchanged.

## 4. For the five TCP fixture records, the service port occurs on three client-to-server and two server-to-client records. Explain the count difference between directional and either-endpoint predicates.

**Model answer:** Either endpoint returns five, destination returns three and source returns two for this fixture. Directional qualifiers match a field, not application role in general.

## 5. A Boolean expression excludes UDP from the nine-frame fixture. Which classes and counts remain?

**Model answer:** Seven remain: five TCP and two ICMP. Negation removes exactly matches of the predicate; ICMP is not UDP.

## 6. Why might output arrive late in a pipeline even though traffic is arriving?

**Model answer:** Stdout may be buffered. Line buffering flushes completed decoded lines promptly, while packet buffering is different; neither is needed to create the shell pipe itself.

## 7. An analyst passes a binary PCAP directly to a text search. Why is that unreliable?

**Model answer:** Capture records contain binary headers and bytes; text matching can find incidental sequences or skip content. First decode records, then search decoded text or use BPF for packet properties.

## 8. A local capture contains only ICMP echo records. Can absolute TCP sequence display reveal TCP acknowledgment numbers from it?

**Model answer:** No. ICMP echo sequence is a different field. TCP data requires actual TCP records. Use the companion TCP fixture or generate approved local TCP traffic.

## 9. The synthetic TCP client sends HELLO at sequence 100001. What does the expected peer ACK 100006 demonstrate?

**Model answer:** The five payload bytes span [100001,100006). The next expected byte is 100006. This observation concerns the synthetic transport exchange, not file execution.

## 10. A capture file digest changes after merely reading it. What should the analyst do?

**Model answer:** Stop relying on it as the same evidence. Check path, process writing, file identity and timestamps; retain distinct copies and record discrepancy. Read-only analysis should not modify bytes.

## 11. A generated PCAP has nine records, but a filter shows no records for TCP destination port 9000. Why is this expected?

**Model answer:** In this fixture 9000 belongs to the UDP pair while TCP uses 8080. Protocol and direction both matter. Verify via independent record counts.

## 12. Write a short conclusion from an approved loopback capture and offline exercise without falsely claiming full LAN visibility.

**Model answer:** The local interface capture validated capture/read behavior within the authorized WSL environment. Offline fixture validation established expected protocol and direction counts. No demonstration of physical LAN coverage, intrusion or enterprise baseline.

## References

- https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html
- https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html
- https://www.rfc-editor.org/rfc/rfc9293

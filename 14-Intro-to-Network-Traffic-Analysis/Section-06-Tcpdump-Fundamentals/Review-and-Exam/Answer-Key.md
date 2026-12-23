# Explained model answers — Tcpdump Fundamentals

[Practice exam](Exam.md) | [Classroom](../README.md)

Each numbered answer explains the reasoning, rather than merely naming a term. Equivalent technically sound language is acceptable. Questions and model answers are original, with fictional scenarios; they are not restricted HTB questions.

## 1. A machine displays no result for shell command lookup. What two possibilities must be distinguished?

**Model answer:** The binary is not installed or it exists outside the current PATH/namespace. Check package status and authorized environment; do not assume installation is absent from one result.

## 2. A live capture stops after ten packets using a count option. Is that also a time bound?

**Model answer:** No. It ends once ten matching packets arrive, but may wait indefinitely if traffic is absent. Add an appropriate duration bound or interrupt.

## 3. Explain why inspecting a capture with verbose format does not add bytes to the original file.

**Model answer:** Verbosity changes decoding and display. Raw stored packets are unchanged. A capture writer records bytes acquired, not expanded textual output.

## 4. When inspecting Ethernet hex output, why can offsets differ between header-including and header-excluding modes?

**Model answer:** Including link-layer bytes places the IP header after the Ethernet or other link header. Excluding them begins at the network layer; VLAN and cooked link types vary.

## 5. A TCP header has 4,294,967,294 as sequence and a 4-byte segment. What next sequence is expected modulo 2^32?

**Model answer:** 2. The 32-bit space wraps at 4,294,967,296. Compute (4294967294+4) mod 4294967296; SYN/FIN not included here.

## 6. Why might an outgoing packet captured on its own host show an invalid transport checksum?

**Model answer:** Hardware offload can fill the checksum after software capture. Inspect a suitable independent point or host context; avoid concluding corruption or attack immediately.

## 7. At 4 Mb/s, estimate a two-minute wire volume and one storage limitation.

**Model answer:** 4,000,000 × 120 ÷ 8 = 60 MB decimal. PCAP headers, capture filters, drops, truncation and wire overhead affect actual file size.

## 8. Which evidence distinguishes captured application bytes from a displayed port label?

**Model answer:** Decoded protocol fields and reconstructed payload where available; correlate with application logs. A port label is a convention and does not establish service identity.

## References

- https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html
- https://www.rfc-editor.org/rfc/rfc9293

# Explained model answers — Network Traffic Analysis

[Practice exam](Exam.md) | [Classroom](../README.md)

Each numbered answer explains the reasoning, rather than merely naming a term. Equivalent technically sound language is acceptable. Questions and model answers are original, with fictional scenarios; they are not restricted HTB questions.

## 1. A workstation normally contacts a company application twice per minute. Today it contacts a new endpoint once. Is this proof of compromise? Explain.

**Model answer:** No. Novel traffic differs from a baseline, but an approved update, temporary service or changed routing can explain it. Check destination ownership, asset role, timestamp and endpoint process before classifying.

## 2. An edge sensor sees internet traffic but no communication between two hosts in the same VLAN. Explain one plausible reason.

**Model answer:** Same-VLAN frames can be switched locally without crossing the edge observation point. A correctly scoped mirror or host sensor may be needed; absence of capture is not absence of traffic.

## 3. What separates a capture filter from a display filter, and why preserve the raw capture?

**Model answer:** Capture filtering limits acquired evidence. Display filtering changes what is presented from stored evidence. Retaining the authorized original permits alternative analysis and verification later.

## 4. An analyst observes a sequence of TCP SYN packets without replies. Name two possible nonmalicious explanations.

**Model answer:** A firewall may drop traffic, or the application could be unavailable. Asymmetric capture visibility or loss could also hide replies. Do not conclude scanning or exploitation from SYN alone.

## 5. Compare a packet capture and a flow record for evidence of a file download.

**Model answer:** A full plaintext capture may include application headers and bytes; flow records typically summarize endpoints, timestamps and volumes without the file payload. Neither alone proves execution.

## 6. Which tool characteristic makes a GUI analyzer helpful to a new analyst, and why use a CLI analyzer too?

**Model answer:** A GUI makes protocol trees, stream and conversation views accessible. A CLI enables repeatable, scriptable analysis, remote inspection and selected-field extraction.

## 7. Estimate decimal wire bytes at 20 Mb/s for 30 seconds. Explain why PCAP size might differ.

**Model answer:** 20,000,000 × 30 ÷ 8 = 75,000,000 bytes (75 MB). File headers, capture length, filtering, physical-layer overhead and packet loss alter on-disk size.

## 8. What should a useful detection-to-response workflow do after an approved remediation?

**Model answer:** Repeat representative observations, validate service recovery and control effectiveness, preserve evidence, document outcome and refine detection/baseline. An action alone is not proof of resolution.

## References

- https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html
- https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html
- https://csrc.nist.gov/pubs/sp/800/61/r3/final

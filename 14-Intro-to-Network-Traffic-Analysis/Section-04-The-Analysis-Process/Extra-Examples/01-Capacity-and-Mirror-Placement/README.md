# Worked example — Choose a sensor and calculate capture capacity

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Scenario
An authorized 100 Mb/s mirror receives 80 Mb/s in one direction and 45 Mb/s in the other at peak. Aggregate copy demand is 125 Mb/s, exceeds link capacity by 25 Mb/s, and some frames may drop. 60-second wire volume at 125 Mb/s is 937.5 MB before capture overhead; the mirror cannot carry that sustained input completely.

## Procedure
1. Define whether the investigation needs east-west traffic, internet flows or host-local traffic. Determine whether chosen observation point sees it.
2. Consult mirror capacity, collector pcap drop statistics, disk write capacity, and appropriate retention bounds.
3. Use `stat -c '%s bytes' sample.pcap` only on an approved existing file for actual bytes; do not substitute the estimate for file size. On a UNIX host, file-size accounting may include capture headers, filters and snaplen differences.
4. For quantitative offline practice see the [Section 4 flow comparison exercise](../../README.md). Do not change production switching or sensor placement without approved change control.

## Self-check
A reported zero kernel drops cannot prove zero mirror drops; measurement point and counters differ. Explain which evidence would test both. [NIST incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

# Count captured and displayed frames correctly

[Examples](../README.md) | [Classroom](../../README.md)

Generate workflow-demo using chapter 8. Open the local PCAP, clear filters, use capture properties or capinfos -c. Record total independently; apply `ip.addr == 192.0.2.10 && tcp`, `tcp.port == 49172` and `tcp.port == 3389` sequentially. Compare displayed counts and conversation counts, not the sum of overlapping filters. Reopen original file if needed and compare SHA-256. Actual analyzer output remains the learner's evidence.

## Validation

Record scope, filters, times, relevant frame or event IDs and limitations. Use only the original synthetic artifacts. Remove only your disposable outputs if no longer needed.

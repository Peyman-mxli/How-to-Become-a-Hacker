# Technical deep dive — Presentation, BPF and raw evidence

[Classroom](../../README.md) | [Tcpdump documentation](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) | [BPF documentation](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html)

A packet contains bytes and capture metadata. A capture-time BPF predicate decides which packets reach selected acquisition output. Offline BPF decides which stored packets are processed or printed; it does not erase original bytes. Decoding verbosity, hex/ASCII and name-resolution settings change what is printed, not the stored bytes. A binary capture writer is different from shell stdout redirection of decoded text. For one packet, captured length can be below original length due to snapshot truncation. A missing packet can reflect capture point, filter, loss, or actual absence. Preserve authorized originals and label derived views.

**Check:** Read mixed.pcap twice with two different view options; compare sha256sum. The digest should remain invariant. Do not assume that a filter resulting in zero matches establishes no traffic outside the capture sensor.

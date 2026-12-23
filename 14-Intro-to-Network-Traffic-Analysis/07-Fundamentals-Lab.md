# Section 07 — Fundamentals Lab

[Module index](README.md) | [Expanded classroom](Section-07-Fundamentals-Lab/README.md) | [Section 06](06-Tcpdump-Fundamentals.md)

## Objectives

Develop practical competence with tcpdump and the terminal: verify installation, enumerate interfaces, capture a bounded sample, adjust decoded output, write the sample as PCAP, and reread it with numeric display and absolute TCP numbers. Use a private authorized lab only. The source has five practical tasks, nine questions (360 available XP), and section completion (20 available XP); these are not earned or accepted yet.

## Practical workflow

| Milestone | Required concept | Evidence to validate |
|---|---|---|
| 1 | Locate the executable and check capability | Actual executable path/version |
| 2 | Enumerate devices and observe bounded traffic | Actual interface and captured records |
| 3 | Compare verbosity, byte formatting, numeric names and relative TCP numbers | Actual output; distinguish ICMP echo sequence from TCP |
| 4 | Save an approved bounded capture | File existence/size and capture counts |
| 5 | Read the same saved capture with numeric and absolute sequence formatting | Actual decoded output; if no TCP, note limitation and use a separate original TCP fixture |

The learner will execute each step in their WSL2 Ubuntu environment, using approved local-only traffic where possible. No learner execution is claimed yet. The WSL guest is not equivalent to a physical broadcasting LAN; a loopback sample specifically tests tool function, not enterprise-wide baseline. Start a listener before generating benign local traffic, limit duration/count, preserve source capture and document permissions, coverage and uncertainty. Never capture unrelated third-party traffic.

## Key mechanisms

Capture-time BPF expressions constrain which frames enter a saved file; offline BPF constrains the working view without modifying input. Port qualifiers default to either endpoint; explicit source/destination narrows direction. Boolean negation excludes a class, and ICMPv4/ICMPv6 require distinct protocol handling. Shell pipes pass decoded stdout to tools such as grep; buffering affects when output arrives, not whether pipes are supported. Binary PCAP is distinct from decoded text; use an actual packet parser before text matching. Formatting switches for verbosity and hex/ASCII change the display, while raw writing stores captured bytes. Relative sequence display is the usual TCP presentation after a reference exists; absolute display shows wire numbers. A protocol port or rare flow does not establish compromise.

## References

[Ubuntu tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html), [libpcap filter syntax](https://manpages.ubuntu.com/manpages/noble/man7/pcap-filter.7.html), [GNU grep](https://www.gnu.org/software/grep/manual/grep.html), [WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking), [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293).

## Checkpoint

Theory and practice instructions documented. Actual learner tasks pending (0/5); first command requested is executable lookup. Nine answer candidates independently cross-checked with matching course discussions and official manuals, now supplied privately with individual copy buttons; acceptance pending. No score or platform completion claimed.

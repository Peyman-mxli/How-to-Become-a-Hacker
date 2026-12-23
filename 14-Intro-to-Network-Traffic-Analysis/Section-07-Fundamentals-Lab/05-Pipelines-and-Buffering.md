# Shell pipes, buffering and searchable text

[Classroom](README.md) | [Core lesson](../07-Fundamentals-Lab.md)

## Mechanism
A pipe passes stdout of one command to stdin of another; stderr remains separate unless redirected. tcpdump normally writes decoded summaries to stdout in read mode. With line buffering enabled by lowercase l option, lines are delivered promptly to a downstream consumer instead of waiting for larger blocks. Packet-buffered -U has different output semantics and may flush pcap data written with -w. An ordinary shell pipe is already valid without changing buffering. Binary capture bytes do not become readable packet summaries when piped straight into grep; decode them first.

## Example
```bash
tcpdump -nn -r mixed.pcap | grep -F '192.0.2.10'
```
The source is read-only; -F searches literal text, avoiding dot regex interpretation. For prompt live output add the line-buffering option documented in tcpdump's manual (and bound capture). grep -c counts output lines, not necessarily packets: verbose or hex output can span multiple lines. grep exit 1 means no match, not necessarily an error; stderr diagnostics are excluded. Prefer native BPF when selecting packet properties; grep is supplementary for text review. Avoid publishing sensitive payloads. [Tcpdump manual](https://manpages.ubuntu.com/manpages/noble/man8/tcpdump.8.html) · [GNU grep manual](https://www.gnu.org/software/grep/manual/grep.html)

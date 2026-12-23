# BPF filter language versus shell and application filters

[Deep dives](../README.md)

The shell parses the command first. Single quotes protect BPF parentheses, exclamation mark, ampersand and comparisons from shell syntax. Inside the expression, `and` and `or` share classic pcap-filter precedence with left association, while negation binds tightly; explicit grouping removes ambiguity. A protocol qualifier (tcp), direction (src/dst), type (port/host/net) and value (number/address) form a useful mental model. Some abbreviation rules inherit qualifiers, but repeating them avoids mistakes. `tcpdump -d -r mixed.pcap 'tcp and port 8080'` prints a compiled program; compilation only proves accepted syntax, not the correctness of the analyst's question. Wireshark capture filters are BPF; Wireshark display filters use a separate language, such as `tcp.port == 8080`. grep searches rendered text, not packet fields. Document the expression and the intended scope together.

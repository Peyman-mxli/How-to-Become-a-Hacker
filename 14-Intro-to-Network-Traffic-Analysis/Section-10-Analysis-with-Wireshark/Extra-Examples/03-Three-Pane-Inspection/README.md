# Inspect one frame in the three panes

[Examples index](../README.md)

Generate training.pcap from Section 9. Open the file in Wireshark (File > Open) or Termshark (`termshark -r training.pcap`), apply display filter `frame.number == 13`. Packet list should show the GET request on frame 13 in the fictional capture if decoded normally. Select the row, expand Ethernet/IPv4/TCP and HTTP tree, then select TCP source port; verify the relevant bytes in the Packet Bytes pane (source port 51001 decimal = 0xc739, destination 80 = 0x0050). In the original Ethernet + 20-byte IPv4 + 20-byte TCP fixture, TCP header begins at byte offset 34 decimal; payload begins at 54. ASCII GET starts `47 45 54 20` in the captured bytes. Real captures may have variable headers, so don't hardcode offsets when decoding unknown files. Clear filter to restore 17 rows. Observe time display format and frame numbering. No network activity.

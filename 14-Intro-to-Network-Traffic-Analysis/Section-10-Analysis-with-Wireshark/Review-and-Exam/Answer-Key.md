# Explained model answers

[Exam](Exam.md) | [Classroom](../README.md)

5 marks per item (3 core, 2 explanation); accept equivalent technically correct reasoning.

## 1. Which tool is best suited to automated analysis on a server without a desktop, and why?

TShark shares Wireshark dissectors and can produce fields in shell pipelines; Termshark is a separate interactive terminal UI depending on TShark.

## 2. Why is a supported Ethernet adapter not proof you can capture all traffic on a switched LAN?

Capture point, switching, authorization, mirror configuration and virtual interfaces limit visibility; promiscuous mode only accepts frames delivered to the interface.

## 3. Explain the role of Dumpcap, libpcap and Npcap.

Dumpcap handles capture separately; libpcap provides capture/filter capability on Unix-like systems and Npcap supplies Windows capture support. Analysis of readable files generally needs no capture privilege.

## 4. What do -i, -L, -c and -a duration:10 mean in TShark?

Select interface, list supported link types, limit count, stop after duration. An actual interface and permission are needed for live capture.

## 5. Differentiate -w, -F, -W n and -P.

-w writes raw packets; -F selects format; -W n adds supported pcapng address resolution records; -P prints summaries alongside file output.

## 6. A packet row displays DNS but its details show Ethernet, IPv4 and UDP. Explain why.

Packet list typically shows highest relevant decoded protocol; details expose encapsulated lower layers and fields. UDP carries DNS in this example.

## 7. Explain hex bytes 47 45 54 20 and the limits of ASCII output.

They encode GET followed by space. ASCII replaces nonprintables and cannot decrypt or necessarily reassemble messages; confirm source data.

## 8. A saved file is named sample.pcap but its internal format is pcapng. Why is this possible?

The extension does not select or prove the file format. TShark defaults to pcapng unless configured otherwise; select -F pcap explicitly and verify.

## 9. Compare an authorized live BPF tcp port 80 filter with viewing http.request in a saved capture.

BPF restricts captured packets by transport port; display selects decoded HTTP requests from retained data. TCP/80 includes non-HTTP and handshake traffic, and HTTP can occur on other ports.

## 10. How do you retain DNS packets while excluding all TCP packets involving port 80 in Wireshark?

Use not (tcp.port == 80); direct tcp.port != 80 requires existing field and may differ on older versions.

## 11. What does a green filter bar prove and what doesn't it prove?

Valid syntax under installed parser, not that the filter matches expected traffic, is authorized or answers the investigative question.

## 12. Why might breaking a large capture into smaller parts change a stream analysis result?

Reassembly, request/response context and protocol identification can cross file boundaries; retain original, document derived boundaries and inspect original if necessary.

Below 48/60: review relevant chapters, then retake without the key.

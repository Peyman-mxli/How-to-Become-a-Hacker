# Wireshark architecture, platforms and scope

[Classroom index](README.md)

## Learning objectives
Understand the roles of Wireshark, TShark, Termshark and Dumpcap, choose an appropriate platform and correctly interpret capture visibility.

Wireshark is a free, open-source protocol analyzer with a Qt desktop interface and many protocol dissectors. TShark is its command-line counterpart; it shares the dissection engine and display filter language. Dumpcap handles privileged packet capture while the UI and dissectors can normally run without elevated privileges. On Windows Npcap supplies the capture driver; on Unix-like systems libpcap supports packet capture. Termshark is a separate terminal user interface that depends on TShark. Tcpdump is a different CLI tool using libpcap and its own packet rendering.

Potential media include Ethernet, Wi-Fi/IEEE 802.11, PPP/HDLC, ATM, Bluetooth, USB, Token Ring, Frame Relay and FDDI, depending on OS, device, drivers, link type and capture support. A tool that can decode a file with a given link type is not necessarily able to capture that medium on a particular laptop. Managed Wi-Fi often exposes ordinary traffic rather than all 802.11 frames; monitor mode may need compatible hardware/drivers. Promiscuous mode does not cause a switch to mirror other hosts' unicast traffic. WSL2 virtual interfaces see guest/virtual network traffic, not necessarily the Windows physical adapter's whole link. Prefer Windows native Wireshark for Windows adapter analysis and WSL TShark for WSL traffic. Capture only authorized traffic, minimize sensitive data and avoid root-running the GUI.

Wireshark supports decryption in selected circumstances for IPsec, ISAKMP/IKE, Kerberos, SNMPv3, TLS, WEP and WPA/WPA2. This does not break encryption: correct authorized key material, protocol/version and sufficient handshake/context are required; AEAD, forward secrecy and protocol-specific limitations apply. Do not collect or share real secrets or session keys. For encrypted protocols without keys, report packet metadata and visibility limits.

## References

- [Wireshark user's guide](https://www.wireshark.org/docs/wsug_html_chunked/)
- [System requirements](https://www.wireshark.org/docs/wsug_html_chunked/ChIntroPlatforms.html)
- [Windows installation](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallWinInstall.html)
- [Wireshark download](https://www.wireshark.org/download.html)
- [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Dumpcap manual](https://www.wireshark.org/docs/man-pages/dumpcap.html)
- [libpcap filter syntax](https://www.wireshark.org/docs/man-pages/pcap-filter.html)
- [Wireshark display filter language](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Termshark upstream](https://github.com/gcla/termshark)

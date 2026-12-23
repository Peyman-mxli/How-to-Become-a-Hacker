# GUI capture lifecycle and evidence retention

[Classroom index](README.md)

Before starting: confirm authorization, network/interface, scope, privacy, capture duration and storage. In Windows native Wireshark select a local adapter; in WSL choose the actual available guest interface, not the assumed Windows adapter. An authorized offline file is safer for learning. For GUI capture, choose Capture > Options, select interface and optional BPF filter, configure stop condition or storage as appropriate, then start. Use controlled benign local traffic only if authorized; stop using toolbar/capture menu. Changing capture options can require a new capture; ensure the previous data is saved, do not silently abandon it. Display filters can change while viewing without restarting capture.

Use File > Save As, choose format explicitly, check file path/disk space and original hash. PCAP is a simple packet-record format, pcapng supports additional blocks/metadata including interface descriptions and potentially name resolution or secrets; conversion can lose metadata and multiple-link-type coverage. A filename extension is not proof of its format. To save a selected subset, export specified packets into a new derived file and preserve the original. Plain textual packet export is not raw capture data.

```bash
capinfos training.pcap
sha256sum training.pcap
tshark -n -r training.pcap -Y 'dns' -w dns-derived.pcapng
capinfos dns-derived.pcapng
```
Read-only first two (assuming installed tools), third creates separate filtered export; choose a fresh destination and verify its content. Display-filter exports may include dependent packets according to tool behavior, so validate counts rather than infer. Large files consume memory/CPU and can take time for dissection and filtering. Use bounded capture and, if required and authorized, ring buffers; explicitly understand that rotation overwrites oldest data. For an already retained original large capture, use editcap to create smaller derived slices, record hashes and boundaries; do not split without considering conversations crossing file boundaries. Keep original immutable, record times, filters, tool version and capture loss.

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

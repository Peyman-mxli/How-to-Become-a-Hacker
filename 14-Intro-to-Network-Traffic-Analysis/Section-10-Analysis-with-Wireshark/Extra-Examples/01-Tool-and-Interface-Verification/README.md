# Choose and verify a tool

[Examples index](../README.md)

```bash
command -v wireshark
command -v tshark
command -v termshark
tshark -v
tshark -D
```
Expected if installed: actual executable location, version and environment-specific interfaces. On Windows prefer native Wireshark's adapter list; on WSL the interfaces may be virtual and named differently. No requirement to see a specific interface or to install missing tools. If listing fails, check package/path, installed capture driver and authorized permission policy. Use the GUI without elevation for offline reading. No live capture performed.

# Installation and platform verification

[Classroom index](README.md)

The course lists historical Windows hardware requirements. The official guide lists modern 64-bit Intel or Arm processors (32-bit Windows last officially supported in 3.6), roughly 500 MB available memory and disk as baseline, a modern display (1280 × 1024 recommended), compatible capture adapter and Universal C Runtime. Large captures require considerably more RAM/storage; supported Windows versions depend on the current release and lifecycle. Windows 11 is a suitable modern platform if the release and architecture match; verify official downloads and requirements before install. Windows 10/Server support varies by release and version; do not install an obsolete branch merely for compatibility. Npcap is bundled for live capture; offline reading can work without it. Installation may need administrator approval. Validate installer checksum against trusted official release data and verify signing; never install arbitrary third-party binaries.

Windows PowerShell: inspect installed executable and version:
```powershell
Get-Command wireshark, tshark -ErrorAction SilentlyContinue
Get-FileHash .\Wireshark-installer.exe -Algorithm SHA256
Get-AuthenticodeSignature .\Wireshark-installer.exe
& "C:\Program Files\Wireshark\tshark.exe" -v
```
The installer path is a placeholder; replace it with the actual official file. Get-FileHash computes a hash, which needs a trusted expected value. Verify valid signer provenance. The conventional installation directory may differ; Get-Command only searches PATH and command resolution.

On Ubuntu/WSL2:
```bash
command -v wireshark
command -v tshark
apt-cache policy wireshark tshark termshark
# If missing and explicitly approved:
sudo apt update
sudo apt install wireshark tshark
wireshark --version
tshark -v
```
`which` also locates programs on PATH; installation directories vary (`/usr/bin` is common, not necessarily /usr/sbin). A no-result does not prove the file is absent anywhere. apt-cache policy shows candidate versions; sudo apt install modifies system packages only when authorized. Package prompts may ask whether non-superusers should capture packets; follow local policy and configured capture-group permissions; do not grant everyone capabilities or run the entire GUI as root. Offline analysis of an owned/readable file generally needs no capture privileges. On Linux without desktop use TShark or Termshark. No installation performed by the author.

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

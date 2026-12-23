# PCAP to minimal PCAPNG conversion

[Examples index](../README.md)

```bash
python3 generate_training_pcap.py training.pcap
python3 verify_training_pcap.py training.pcap
sha256sum training.pcap
python3 convert_fixture_to_pcapng.py training.pcap training.pcapng
python3 verify_pcapng_fixture.py training.pcap training.pcapng
sha256sum training.pcap training.pcapng
```
Expected: 17 exact packet records and timestamp/length/byte preservation, separate output hashes because file containers differ. Inspect both files using capinfos or open each in Wireshark when available. Original Python teaching converter only supports the specified complete Ethernet microsecond little-endian fixture layout and refuses overwrites. Keep the original, avoid treating the converter as a general-purpose metadata-preserving forensic tool. Clean up only generated disposable files.

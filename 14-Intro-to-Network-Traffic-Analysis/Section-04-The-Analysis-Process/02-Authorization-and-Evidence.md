# Authorization, privacy and evidence integrity

[Classroom index](README.md) | [Section lesson](../04-The-Analysis-Process.md)

## Learning goals and implementation

Before observing organizational traffic, obtain written authorization covering custodian, interfaces/VLANs, endpoints, capture periods, sensitive data handling, retention, permitted analysis and escalation contact. Packet copies may include confidential content even when the analyst only needs header metadata. Do not silently extend authorization to other users, Wi-Fi networks, VPN sessions or third-party infrastructure.

### Evidence workspace (Linux, local-only)

```bash
umask 077
mkdir -p "$HOME/nta-private"
cd "$HOME/nta-private"
sha256sum approved.pcap > approved.pcap.sha256
sha256sum -c approved.pcap.sha256
```
`umask 077` restricts permissions on newly-created files. `mkdir -p` creates missing directories, `sha256sum` records file integrity, and `-c` validates the saved digest. Hashes detect changes relative to a trusted digest; they cannot prove the original is authentic. The file must already exist and be approved. Keep the original read-only according to organizational procedure, retain a separate working copy and track transfers, access and UTC timestamps. Never commit captures or identifiers to a public repository.

### Minimum metadata

Record observation location, interface and link type, capture limits/filter, start/end UTC, clock source, tool version, capture statistics, truncation, custody and who may review results. Use redacted extracts for reporting. Retain or delete only in accordance with authorized process; never destroy incident evidence impulsively.

### Optional exercise

Hash the supplied fictional CSV twice and compare. Create a separate redacted working copy, hash it, and record why the digest differs. Do not alter the original. Remove only the disposable copy when finished.

### Troubleshooting

If verification fails, stop analysis of the affected original and identify whether bytes or the digest changed. Reacquire only from the authorized custodian. A display filter does not erase data from the file.

Reference: [NIST design guidance](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-94.pdf).

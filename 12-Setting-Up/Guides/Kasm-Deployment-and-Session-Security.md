# Kasm deployment and session security

Use dedicated supported Linux server, verified release, sufficient disk/RAM and approved network. Kasm 1.17 documented baseline: 2 cores, 4 GB RAM, 50 GB SSD, plus session resources. WSL/LXC discouraged. Check port 443 conflicts and TLS identity. Keep generated admin/user/database/Redis credentials and manager/registration tokens private.

## Troubleshooting
| Symptom | Check |
|---|---|
| Installation fails | OS support, disk, RAM, archive provenance, Docker compatibility |
| HTTPS unavailable | Approved network, listener, TLS and server address |
| Session pending | Agent capacity and image availability |
| Image fails | Architecture, registry trust, network |
| Data persists | Profile, volume, download, logs and retention settings |

Use separate ordinary session account, restrict clipboard and transfers, review logs and delete test session explicitly. Do not equate disconnect with deletion. No actual deployment. See [installation chapter](../Section-19-Isolation-and-Sandboxing/05-Kasm-Workspaces/README.md).
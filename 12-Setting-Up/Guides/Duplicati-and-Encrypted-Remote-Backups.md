# Duplicati — encrypted local and SFTP backup

[Lesson](../06-Backups-and-Recovery.md)

## Architecture
Client reads selected files, splits content into blocks, deduplicates, compresses and encrypts volumes before transfer. Metadata and local database track versions and blocks. Destination may be local folder, Google Drive, OneDrive, Amazon S3, Dropbox or SFTP. Account quotas, permissions, retention and costs vary. AES encryption is default; GPG option requires compatible binaries/configuration. Local database is sensitive; restore from destination is possible without it but may take longer.

## Optional lab C — setup and local file restore
Use official downloads and matching package architecture. Linux Debian-family GUI package example: download verified current .deb, inspect filename and metadata, then sudo apt install ./ACTUAL_FILENAME.deb (replace placeholder); review changes. Start duplicati if installed; access actual local UI, typically localhost:8200. Windows uses official installer. Keep management UI loopback-only and authenticated, check installed release setup. Do not expose it remotely. No install or service start required here.
Create synthetic source/restore directories as in Pika guide, destination outside source. Add backup with unique name, AES encryption and secure passphrase; select local folder destination and only synthetic source; review filters, schedule and retention; run manually. Record success and warnings. Change note, run second version. Restore original version to separate directory; compare SHA-256. Test restore using repository and passphrase in a clean approved client separately if feasible. Do not overwrite originals or discard database/configuration. No cloud account access.

## Optional lab D — plan SFTP destination and identity
SSH = Secure Shell; SFTP runs over SSH. Client key proves account identity; server host key proves endpoint identity; backup passphrase protects content at rest. These are separate. On approved Linux client, use a unique unused key path:
```bash
keydir=$(mktemp -d) || exit 1
ssh-keygen -t ed25519 -f "$keydir/backup_training"
ssh-keygen -lf "$keydir/backup_training.pub"
```
-t chooses Ed25519; -f specifies exact new key path; enter strong passphrase interactively; .pub is public key, other file is private. -l shows fingerprint; -f selects file. No key is transmitted. In a real approved backup workflow, store private key securely and provision only public key for dedicated least-privilege account on owned server. Confirm installed Duplicati version supports key format/passphrase handling; don't remove passphrase simply to make automation work. Use approved server hostname/IP and port, dedicated destination path, account and SSH key option; verify server fingerprint independently, never accept unknown key blindly. Test connection only after authorization. Source IP/port are illustrative and not used. Protect backup destination from source compromise with independent offline/immutable copy where supported. No remote server or connection used in this lesson.

## Filters and retention
Include only necessary directories, exclude known regenerable content; regex rules match paths according to tool-specific semantics. Preview with synthetic file list, test both included and excluded cases. Avoid broad rules that silently omit required data. Schedule based on RPO, monitor missed runs. Retention removes versions; immutable lock policy can prevent deletion until expiration, with storage cost tradeoff. Encryption is not compliance by itself. Store secrets outside public repository, protect OAuth/API tokens and exported configs.

## Troubleshooting
Port in use: inspect actual local server address, don't expose externally. Destination full: check quota and retention, avoid deleting volumes manually. SSH failure: verify approved host, port, fingerprint, key compatibility and permissions. Restore with missing local DB: use supported direct restore workflow, may rebuild metadata. Wrong passphrase: obtain approved recovery secret. Always restore to alternate directory first. All examples unexecuted.
## References — reviewed December 12, 2026
- [Pika Backup](https://flathub.org/en/apps/org.gnome.World.PikaBackup), [GNOME help](https://help.gnome.org/pika-backup/index.html), [recovery](https://help.gnome.org/pika-backup/recovery-pika.html)
- [Borg 1.4 encryption](https://borgbackup.readthedocs.io/en/stable/usage/init.html), [integrity checks](https://borgbackup.readthedocs.io/en/stable/usage/check.html), [security](https://borgbackup.readthedocs.io/en/stable/internals/security.html)
- [Duplicati installation](https://docs.duplicati.com/getting-started/installation), [setup](https://docs.duplicati.com/getting-started/set-up-a-backup-in-the-ui), [encryption](https://docs.duplicati.com/technical-details/understanding-backup/encryption-algorithms), [SFTP](https://docs.duplicati.com/backup-destinations/standard-based-destinations/sftp-ssh-destination), [restore](https://docs.duplicati.com/getting-started/restoring-files)
- [CISA ransomware guide](https://www.cisa.gov/stopransomware/ransomware-guide), [Equifax GAO report overview](https://www.gao.gov/products/gao-18-559), [CFPB Equifax case](https://www.consumerfinance.gov/enforcement/actions/equifax-inc/)

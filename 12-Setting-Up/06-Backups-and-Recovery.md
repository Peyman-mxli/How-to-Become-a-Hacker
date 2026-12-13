# 06 — Backups and Recovery

Module 12 | Section 6/22 | December 12, 2026

[Module index](README.md) · [Pika and Borg](Guides/Pika-Backup-and-Borg.md) · [Duplicati and SFTP](Guides/Duplicati-and-Encrypted-Remote-Backups.md) · [Disaster recovery](Guides/Backup-Strategy-and-Restore-Testing.md) · [Commands](Tools/06-Backup-and-Recovery-Commands.md) · [Visual atlas](Assets/06-Backups-and-Recovery.svg) · [Offline tools](Assets/06-Backups-and-Recovery-Interactive.html)

## Objectives
Understand backup as a recoverability control and recovery as an incident-response capability. Design independent copies, encrypted repositories, verified transfers and repeatable restore drills. The supplied section illustrates Pika Backup and Duplicati, without a mandatory graded task.

## Risk and case context
The source cites the 2021 Colonial Pipeline ransomware incident and 2017 Equifax breach as motivation. Colonial illustrates operational disruption and the importance of independent recovery; the exact causal claim that isolated backups enabled its recovery is not independently established here (direct CISA page inaccessible). Equifax illustrates incident response and data exposure; CFPB reports approximately 147 million affected consumers. Backups restore availability but cannot reverse disclosure of data. Protect backups as sensitive assets and test their resilience without damaging real repositories.

## Backup architecture
3-2-1 = three copies including original, two distinct media, one offsite. Supplement with an offline or appropriately immutable copy, separate credentials, monitoring and tested restoration. Synchronization is not automatically backup: deletions and corruption can propagate. Snapshots may depend on source storage. Full backup copies the selected dataset; incremental stores changes since prior backup; differential changes since last full; deduplication shares repeated content across versions; encryption protects confidentiality, not availability. Different techniques can coexist.
RPO (Recovery Point Objective) is tolerable data loss in time; RTO (Recovery Time Objective) is target time to restore service. Set frequency, retention and recovery resources from business needs. A daily schedule and two-week retention are source examples, not universal rules.

## Pika Backup
GNOME graphical file backup app using BorgBackup repositories. Designed for personal data, not complete system/bare-metal recovery. Local drive or supported remote repository, archives represent points in time. Borg chunks data, calculates content identifiers (hash or keyed MAC depending on mode), reuses known chunks, compresses and optionally encrypts. Unchanged content need not be stored again; changed files may reuse chunks too. Shared chunks create dependency on repository integrity.
Source installation:
```bash
sudo apt update -y
sudo apt install flatpak -y
flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak install flathub org.gnome.World.PikaBackup
flatpak run org.gnome.World.PikaBackup
```
Review package candidates and prompts instead of automatically accepting. Flatpak installs apps/runtime separately from APT; Flathub is a repository. App ID identifies Pika. Requires suitable GUI/session and storage access; WSL availability is conditional, no install needed. GUI: Setup Backup → new/existing repository → local/remote location → unique repository name → encryption passphrase → select sources/exclusions → schedule and retention → run → inspect archives → restore sample to separate location. Source uses external HDD and Home excluding caches, archive prefix home, daily 21:00 and two weeks. Retention cleanup can remove historic restore points; do not enable blindly.
Source describes AES-256-CTR: Borg 1.x repokey/keyfile modes use AES-CTR-256 with HMAC-SHA256; mode/version matters, newer Borg designs differ. Keep recovery key/passphrase separately. Integrity check examines existing repository/archive consistency, not a new backup of modified source files. Backup creation is a separate operation. A clean check is not proof of application recovery.

## Duplicati
Cross-platform file backup client with local browser-based management; tray GUI/server/CLI packages differ. Client-side AES encryption default, optional GPG support requires compatible GPG binaries and configuration; not every GPG setup uses RSA. Backup blocks are deduplicated and stored in volumes; metadata/index and local database support efficient restore. Protect database/configuration and credentials; a restore can be reconstructed from repository and passphrase, potentially slower.
Source downloads historical .deb version 2.1.0.5 dated 2025-03-04. Use current official package matching architecture, verify provenance; install local file using sudo apt install ./ACTUAL_FILENAME.deb only after review. GUI command duplicati starts tray client where supported. Local web UI generally port 8200; verify actual address/authentication, never expose dashboard publicly. Windows installer also available.
Add backup → name/description → encryption and unique passphrase → destination → source selection/filter → schedule → retention → run/inspect → restore. Destinations include local storage, Google Drive, OneDrive, S3, SFTP and Dropbox, subject to account terms and quotas. Do not connect accounts for conceptual lesson.
Source remote example uses ssh-keygen -t ed25519 to create dedicated public/private key. Use unique path, protect private key and passphrase; install only public key on owned authorized backup server via approved administration. SFTP is SSH File Transfer Protocol (not FTPS); protects transfer and authenticates endpoint. Verify server host fingerprint independently; client identity key differs from host identity key and backup encryption passphrase. Confirm Duplicati key format/passphrase support for installed release. Set host, actual port, dedicated path, account and approved key authentication; test connection. Never reuse HTB example IP/credentials. Include/exclude regex filters require careful testing. Encrypt at rest and in transit; neither guarantees GDPR or HIPAA compliance by itself (source misspells HIPAA).
## Disaster recovery
Detect and contain, preserve evidence, assess safe restore point, prepare clean patched recovery environment, confirm credentials and backup integrity, restore into separate location, validate hashes/content/permissions/application consistency, measure recovery time/data loss, authorize cutover, document findings. No destructive incident simulation: use synthetic files and separate restore folder. Test quarterly or twice yearly as source suggests, and after major changes; schedule based on risk. Backup of files does not necessarily capture running databases, installed software, bootloader or full system; use supported app-consistent backup and OS recovery plan.
## Status
No mandatory questions or graded practical; +10 displayed, earned XP unverified. Supplemental examples only in GitHub; no actual Pika/Duplicati installation, cloud/SFTP connection, backup, restore, schedule, deletion or personal-file access performed. Next actual Section 7/22.
## References — reviewed December 12, 2026
- [Pika Backup](https://flathub.org/en/apps/org.gnome.World.PikaBackup), [GNOME help](https://help.gnome.org/pika-backup/index.html), [recovery](https://help.gnome.org/pika-backup/recovery-pika.html)
- [Borg 1.4 encryption](https://borgbackup.readthedocs.io/en/stable/usage/init.html), [integrity checks](https://borgbackup.readthedocs.io/en/stable/usage/check.html), [security](https://borgbackup.readthedocs.io/en/stable/internals/security.html)
- [Duplicati installation](https://docs.duplicati.com/getting-started/installation), [setup](https://docs.duplicati.com/getting-started/set-up-a-backup-in-the-ui), [encryption](https://docs.duplicati.com/technical-details/understanding-backup/encryption-algorithms), [SFTP](https://docs.duplicati.com/backup-destinations/standard-based-destinations/sftp-ssh-destination), [restore](https://docs.duplicati.com/getting-started/restoring-files)
- [CISA ransomware guide](https://www.cisa.gov/stopransomware/ransomware-guide), [Equifax GAO report overview](https://www.gao.gov/products/gao-18-559), [CFPB Equifax case](https://www.consumerfinance.gov/enforcement/actions/equifax-inc/)

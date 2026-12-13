# Pika Backup and Borg — local encrypted file archives

[Lesson](../06-Backups-and-Recovery.md)

## How it works
Pika is a graphical front end; Borg supplies the archive engine. Repository holds chunks and metadata; archives are logical snapshots of selected files. Deduplication stores repeated content once, so archive sizes do not add directly to disk usage. Compression reduces compressible data; encryption protects stored bytes; authentication detects tampering. Borg 1.x AES-CTR/HMAC modes differ from newer releases. Check repository version before mixing clients. Pika does not support full system recovery.

## Optional lab A — install only if needed
On compatible native Linux desktop, check APT candidate with apt-cache policy flatpak. Review simulation apt-get -s install flatpak. If needed:
```bash
sudo apt install flatpak
flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak install flathub org.gnome.World.PikaBackup
flatpak run org.gnome.World.PikaBackup
```
sudo elevates; remote-add registers repository; --if-not-exists avoids duplicate creation; install obtains app/runtime; run starts GUI. Review prompts and actual storage permissions. Existing WSL may lack suitable GUI/background scheduling; no need to modify it. No commands run.

## Optional lab B — controlled backup and restore
Create a dedicated scratch source directory and separate empty repository folder on owned storage. Do not select Home or personal folders for first test. Example:
```bash
root=$(mktemp -d) || exit 1
mkdir "$root/source" "$root/restore"
printf '%s\n' 'Training version 1' > "$root/source/note.txt"
sha256sum "$root/source/note.txt"
printf 'Scratch path: %s\n' "$root"
```
mktemp creates unique directory; mkdir creates separate folders; printf writes synthetic content; sha256sum produces baseline digest. In Pika create a repository at a new dedicated destination outside source, choose encryption, store unique passphrase/key securely, include only source, inspect exclusions. Run first backup; record archive name/status. Modify synthetic note to version 2; run second backup. Browse first archive using GNOME Files/Pika and copy note into restore directory. Compare digest of restored note to original recorded digest; expected equality for v1. Never overwrite original. Check v2 separately. No actual outcome observed.

## Scheduling and integrity
Choose frequency from RPO; retention from policy and capacity. Daily 21:00 and 14 days is an example only. Excluding caches can save space but check whether any needed data is in excluded folders. Archive prefix labels archives; schedule depends on running monitor, accessible destination and host power. Integrity checks verify stored archive consistency; not updates to source data. For compatible Borg 1.x and a known owned repository, consult borg check --verify-data documentation; check may be resource-intensive. Avoid repair mode on original repository. Test file restore and separate copy; don't prune to free space before verifying retention and recovery.

## Troubleshooting
Disk unavailable: reconnect correct device, check mounted destination; don't silently create replacement path. Incorrect passphrase: recover from approved storage, no reset of encryption. Insufficient space: review retention and backup health, do not delete repository chunks manually. GUI unavailable: defer to supported desktop, not unnecessary WSL changes. Corruption: preserve repository, use independent backup and vendor guidance. Record actual status/errors privately. No live lab performed.
## References — reviewed December 12, 2026
- [Pika Backup](https://flathub.org/en/apps/org.gnome.World.PikaBackup), [GNOME help](https://help.gnome.org/pika-backup/index.html), [recovery](https://help.gnome.org/pika-backup/recovery-pika.html)
- [Borg 1.4 encryption](https://borgbackup.readthedocs.io/en/stable/usage/init.html), [integrity checks](https://borgbackup.readthedocs.io/en/stable/usage/check.html), [security](https://borgbackup.readthedocs.io/en/stable/internals/security.html)
- [Duplicati installation](https://docs.duplicati.com/getting-started/installation), [setup](https://docs.duplicati.com/getting-started/set-up-a-backup-in-the-ui), [encryption](https://docs.duplicati.com/technical-details/understanding-backup/encryption-algorithms), [SFTP](https://docs.duplicati.com/backup-destinations/standard-based-destinations/sftp-ssh-destination), [restore](https://docs.duplicati.com/getting-started/restoring-files)
- [CISA ransomware guide](https://www.cisa.gov/stopransomware/ransomware-guide), [Equifax GAO report overview](https://www.gao.gov/products/gao-18-559), [CFPB Equifax case](https://www.consumerfinance.gov/enforcement/actions/equifax-inc/)

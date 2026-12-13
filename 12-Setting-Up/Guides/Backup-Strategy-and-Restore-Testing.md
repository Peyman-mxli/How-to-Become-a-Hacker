# Backup strategy, RPO/RTO and disaster recovery

[Lesson](../06-Backups-and-Recovery.md)

## Design
Inventory critical files, application databases, configuration, dependencies, keys and owners. Separate file backup from system image and application-consistent database backup. 3-2-1: original + local copy + offsite copy, two media, independent failure domains; add offline or immutable copy. A second folder on one drive is not independent. Git version history protects committed code but not untracked files, databases or all secrets; sync is not an independent backup. Encrypt stored content and transport, protect recovery credentials separately, use least privilege and monitor failures.
RPO is acceptable loss interval; RTO is target restoration time. Example: daily successful backup at 21:00, failure next day 15:00, last recoverable version 18 hours old; daily schedule does not guarantee recovery if a run failed. RTO 2 hours means target for restoring service, not backup duration. Retention defines historical versions; choose risk-based frequency and retention. Offsite storage may cost money; no purchase required for conceptual lab.

## Optional lab E — safe restore rehearsal without extra tools
```bash
root=$(mktemp -d) || exit 1
mkdir "$root/source" "$root/backup" "$root/restore"
printf '%s\n' 'Synthetic record' > "$root/source/note.txt"
cp -- "$root/source/note.txt" "$root/backup/note.txt"
sha256sum "$root/source/note.txt" "$root/backup/note.txt"
cp -- "$root/backup/note.txt" "$root/restore/note.txt"
cmp -- "$root/source/note.txt" "$root/restore/note.txt"
echo "$?"
```
cp copies exact file; -- ends options; sha256sum prints digest; cmp compares bytes (no output if identical); echo $? immediately reports comparison exit status (0 equal, 1 different, >1 error). Expected equal hashes and zero status. This demonstrates restore validation only, not encrypted backup or independent media. Never delete real files to simulate loss. Inspect and remove only three synthetic files and empty directories if desired. No execution claimed.
## Optional lab F — recovery tabletop
1. Declare synthetic incident, identify scope; contain affected host and preserve evidence.
2. Choose last known clean version, not merely most recent; verify repository, keys and integrity.
3. Prepare clean supported target, isolate from affected environment.
4. Restore data separately; verify hashes, permissions, application/database consistency and absence of unwanted changes.
5. Measure elapsed time against RTO and age of recovery point against RPO.
6. Obtain owner approval before cutover, monitor, document gaps and update continuity plan.
Record date, owner, data scope, backup timestamp, restore destination, actual duration, verification, failures, corrective owner. Test twice yearly/quarterly as source suggests and after changes. No real outage, ransomware or data destruction simulated.
## Case lessons and limitations
Colonial Pipeline: operational resilience and recovery matter; exact role of isolated backups not verified from source's linked CISA page (direct access failed). Equifax: incident response and confidentiality matter; approximately 147 million affected per CFPB, backups cannot undo data exfiltration. GDPR/HIPAA compliance requires broader controls and jurisdiction-specific review; encryption alone is insufficient. References are educational, not legal advice.
## References — reviewed December 12, 2026
- [Pika Backup](https://flathub.org/en/apps/org.gnome.World.PikaBackup), [GNOME help](https://help.gnome.org/pika-backup/index.html), [recovery](https://help.gnome.org/pika-backup/recovery-pika.html)
- [Borg 1.4 encryption](https://borgbackup.readthedocs.io/en/stable/usage/init.html), [integrity checks](https://borgbackup.readthedocs.io/en/stable/usage/check.html), [security](https://borgbackup.readthedocs.io/en/stable/internals/security.html)
- [Duplicati installation](https://docs.duplicati.com/getting-started/installation), [setup](https://docs.duplicati.com/getting-started/set-up-a-backup-in-the-ui), [encryption](https://docs.duplicati.com/technical-details/understanding-backup/encryption-algorithms), [SFTP](https://docs.duplicati.com/backup-destinations/standard-based-destinations/sftp-ssh-destination), [restore](https://docs.duplicati.com/getting-started/restoring-files)
- [CISA ransomware guide](https://www.cisa.gov/stopransomware/ransomware-guide), [Equifax GAO report overview](https://www.gao.gov/products/gao-18-559), [CFPB Equifax case](https://www.consumerfinance.gov/enforcement/actions/equifax-inc/)

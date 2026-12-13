# Section 6 — Backup and recovery command reference

[Lesson](../06-Backups-and-Recovery.md)

| Command or token | Meaning and limitations |
|---|---|
| sudo apt update -y | Refresh package indexes; -y accepts ordinary prompts |
| sudo apt install flatpak | Install Flatpak after reviewing dependencies |
| flatpak remote-add --if-not-exists flathub URL | Register Flathub if not already configured; use official repository URL |
| flatpak install flathub org.gnome.World.PikaBackup | Install Pika and required runtimes from Flathub |
| flatpak run org.gnome.World.PikaBackup | Start Pika in suitable graphical session |
| borg --version | Installed Borg version; check repository compatibility |
| borg check --verify-data REPO | Borg 1.x cryptographic data verification for exact authorized repository; potentially expensive; not a new backup |
| cd ~/Downloads | Change to Downloads under Linux home |
| sudo apt install ./ACTUAL_FILENAME.deb | Install reviewed local package; replace placeholder with actual file |
| duplicati | Launch installed GUI/tray program on supported Linux |
| localhost:8200 | Typical local Duplicati management address; verify actual port and authentication |
| ssh-keygen -t ed25519 | Generate an Ed25519 key pair; specify unique path and passphrase |
| ssh-keygen -lf FILE.pub | Display public key fingerprint |
| mktemp -d | Create unique temporary directory |
| mkdir | Create directories |
| printf '%s\n' | Write text with trailing newline |
| cp -- SOURCE DESTINATION | Copy explicit file; -- ends options |
| sha256sum FILE | Compute digest for comparison against trusted baseline |
| cmp -- FILE1 FILE2 | Compare bytes; 0 equal, 1 different, >1 error |
| echo "$?" | Print immediately preceding command exit status |

No commands executed in Section 6. Never use example filenames or server addresses blindly. Keep private keys/passphrases out of logs and Git. Never repair or prune a valuable repository without verified independent recovery.

[Flathub Pika](https://flathub.org/en/apps/org.gnome.World.PikaBackup) · [Borg checks](https://borgbackup.readthedocs.io/en/stable/usage/check.html) · [Duplicati docs](https://docs.duplicati.com/) · [SFTP](https://docs.duplicati.com/backup-destinations/standard-based-destinations/sftp-ssh-destination)

# Firetools — graphical sandbox management

Firetools is a graphical front end for Firejail, not an independent isolation engine. It uses configured launchers and profiles to start applications and inspect sessions.

## Installation
On supported Linux desktop with Firejail already installed:
```bash
apt-cache policy firetools
apt-get -s install firetools
sudo apt install firetools
firetools
```
Check package, simulate, install after review, launch as normal user. Source -y skips prompts; avoid when learning. Native display support required.

## GUI workflow
Open launcher/sidebar, choose configuration icon, select installed application and relevant profile, review permitted resources, launch, then inspect firejail --list in terminal. UI varies by release. Course RustDesk example shows an application launched under Firejail; for safe practice use a text editor or calculator first. If testing RustDesk, use owned consenting endpoints only, no real credentials in public evidence; network and display permissions may limit functionality. Close application and confirm sandbox terminated.

## Troubleshooting
Missing launcher: check executable and profile. GUI cannot open: check desktop session compatibility; do not disable display security. App opens outside sandbox: inspect process membership, do not infer protection from icon. Cleanup close sessions; optionally remove only newly installed firetools after simulated removal.
Reference: https://manpages.ubuntu.com/manpages/noble/man1/firetools.1.html

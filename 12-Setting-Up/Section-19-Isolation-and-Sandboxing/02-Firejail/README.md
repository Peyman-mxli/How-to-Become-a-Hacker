# Firejail — installation and command-line operation

Firejail creates a restricted Linux process environment using kernel controls and application profiles. It is not a hypervisor or malware detector. Its privileged launcher needs trusted packages and updates.

## Installation on a supported native Linux desktop or disposable VM
```bash
cat /etc/os-release
command -v firejail
apt-cache policy firejail firejail-profiles
apt-get -s install firejail firejail-profiles
sudo apt update
sudo apt install firejail firejail-profiles
firejail --version
```
Check distribution, existing binary and candidate versions. -s simulates dependency changes; update refreshes indexes; install changes system; --version reports version. Review simulation first. Source PPA ppa:deki/firejail is optional and not independently audited; adding it changes package trust. Do not weaken AppArmor, namespace restrictions or existing security to resolve errors. WSLg/Snap/Wayland compatibility varies.

## Safe first examples
```bash
firejail --private --net=none bash
printf '%s\n' "training only"
pwd
ls -la "$HOME"
exit
```
--private provides a temporary home view; --net=none creates a restricted network namespace; bash starts shell; printf writes text; pwd shows directory; ls -la lists visible home entries; exit closes shell. Expected temporary home contents differ from host; do not claim complete filesystem denial. Use normal user, not sudo.
```bash
firejail --list
firejail --tree
```
Run in another terminal while session is open. --list shows running sandboxes; --tree process hierarchy. Empty output after exit can be normal.

## Browser example
firejail --private firefox may work if compatible native Firefox and profile are installed. Check help and actual profile first; do not launch a malicious site. A separate fresh browser profile and no existing session reuse are important; verify process membership. Network access is required to browse; --net=none is for offline tests. Firefox Snap and Firejail may conflict; do not bypass security.

## Troubleshooting and cleanup
Permission/namespace error: check supported OS/kernel and distro documentation. Missing profile: inspect /etc/firejail, do not default to unrestricted execution. Browser delegates to existing instance: close owned test browser or choose supported separate profile mode. GUI failure: use supported native desktop. Exit sandbox; if installed solely for practice, simulate apt-get -s remove firejail firejail-profiles before optional removal. Never remove pre-existing tools.
References: https://firejail.wordpress.com/documentation-2/basic-usage/ and https://manpages.ubuntu.com/manpages/noble/man1/firejail.1.html

# RDesktop — legacy RDP client

RDesktop is a lightweight open-source RDP client. Its older implementation may not interoperate with contemporary NLA/TLS requirements; use FreeRDP as the normal modern option. A GUI display is needed.

## Installation
```bash
command -v rdesktop
apt-cache policy rdesktop
apt-get -s install rdesktop
sudo apt install rdesktop
rdesktop -h
```
First check existing executable, available candidate and simulated changes. sudo apt install installs only if needed; -h displays usage (exit status may be nonzero). Ubuntu Noble lists rdesktop. Do not weaken remote security to make this client connect.

## Commands
```bash
rdesktop -u LABUSER 192.0.2.10
rdesktop -u LABUSER -d LABDOMAIN -g 1280x720 192.0.2.10
rdesktop -u LABUSER -f 192.0.2.10
```
-u selects user, -d domain, -g geometry in pixels, -f fullscreen. The final positional argument is host. -p supplies password; avoid embedding secrets, use interactive prompt where supported. Use assigned authorized address instead of placeholder.

## Exercise and interpretation
On a permitted lab host compare the same account with FreeRDP and RDesktop. Expected outcomes include desktop or a compatibility error; neither is guaranteed. Record exact sanitized error and client version. If FreeRDP succeeds and RDesktop fails during negotiation, investigate client compatibility before touching server policy. Do not disable NLA, TLS validation or firewall. Exit client; if needed simulate package removal before removing only a package installed for this exercise.

## Review
Why is smaller not necessarily safer? Maintenance and protocol compatibility matter. Which syntax differs? RDesktop uses -u and positional host; FreeRDP uses /u: and /v:. Official references: https://www.rdesktop.org/ and https://packages.ubuntu.com/noble/rdesktop.

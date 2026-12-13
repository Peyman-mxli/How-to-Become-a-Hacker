# 19 — Isolation & Sandboxing

Module 12 | Section 19/22 | December 13, 2026

[Module index](README.md) · [Expanded library](Section-19-Isolation-and-Sandboxing/README.md) · [Commands](Tools/19-Sandboxing-Commands.md) · [Visual atlas](Assets/19-Sandboxing.svg) · [Offline simulator](Assets/19-Sandboxing-Interactive.html)

## Objectives
Distinguish isolation from restricted application execution; explain Linux sandbox controls, Firejail, Firetools, Kasm Workspaces, remote browser isolation and session lifecycle. Evaluate residual risks rather than assuming perfect containment.

Isolation separates resources and execution environments. A sandbox constrains an application's allowed operations. Examples include browser process sandboxes, restricted Linux processes, container workspaces and VMs. A suspicious link can still phish the user, fingerprint a browser or exploit a vulnerable environment; use synthetic benign inputs for training rather than opening actual malicious links.

## Firejail
Firejail uses Linux namespaces, seccomp, capabilities and profile-based filesystem/network restrictions. It shares the Linux kernel; a kernel vulnerability or unsafe profile can undermine isolation. Profiles differ by application and version. The original installation uses:
```bash
sudo add-apt-repository ppa:deki/firejail
sudo apt-get update
sudo apt-get install firejail firejail-profiles
firejail
```
sudo elevates package administration; add-apt-repository modifies APT sources; apt-get update refreshes indexes; install installs the named packages; bare firejail starts a sandboxed shell. Prefer checking trusted Ubuntu repository candidates first; a third-party PPA increases trust and maintenance responsibilities. Do not add it unnecessarily. Firejail is privileged software; keep patched and do not disable AppArmor or other protections to make it run. WSL compatibility is not assumed.

## Firetools
The course installs the GUI with sudo apt install firetools -y and launches firetools. -y automatically accepts prompts. The sidebar provides application launchers; the configuration interface selects an application and profile. A RustDesk example launches the remote-support client in a sandbox. Isolation does not authorize remote access; network restrictions may prevent its operation. Never copy displayed live session IDs or passwords into public notes. See standalone GUI guide.

## Kasm Workspaces
Server-hosted browser-accessible application/desktop streaming. The client displays a remote session, while a container on an agent runs the browser/application. Kasm supports self-hosting, centralized policies and remote browser isolation. Zero trust requires continuous identity/access policy; product installation alone does not establish it.

Original 1.17.0 installation example (historical version):
```bash
cd /tmp
curl -O https://kasm-static-content.s3.amazonaws.com/kasm_release_1.17.0.bbc15c.tar.gz
tar -xf kasm_release_1.17.0.bbc15c.tar.gz
sudo bash kasm_release/install.sh
```
cd changes directory; /tmp is temporary shared storage; curl -O uses the remote filename; tar -x extracts, -f names archive; sudo bash executes installer with root privileges. Prefer a private scratch directory, current supported release from official guide, verified checksum/provenance, archive inspection and reviewed installer. Do not run on working Docker Desktop or WSL2. Official Kasm 1.17 requirements specify supported Linux host, minimum 2 cores, 4 GB RAM, 50 GB SSD; sessions require additional resources. Vendor discourages WSL and LXC. Use a dedicated compatible VM or bare-metal machine, no purchase necessary for theoretical lesson.

Installer produces sensitive admin/user credentials, database/Redis credentials and service tokens; store privately, never publish screenshots containing them. Access HTTPS on the server (localhost only when browser runs on same host or appropriate tunnel). Verify TLS trust; default port 443 may conflict with existing service. Admin dashboard shows usage, logins, failures, sessions and images. In Workspaces > Registry select a compatible trusted workspace, such as Brave or Parrot OS when available. Install image, switch to user Workspaces, launch session, browse a benign test page, delete the disposable session. UI labels depend on release. Registry image availability not independently verified.

## Ephemeral is not anonymous
Session teardown can remove writable session state, but persistent profiles, mapped volumes, downloads, logs, browser/account sync, remote sites and backups can retain information. Clipboard, uploads/downloads and network egress require policy. Kasm is not a guarantee against tracking, phishing or container escape. Prefer stronger VM boundaries for hostile workloads.

## Status
One source assessment question (+20 available XP), response supplied privately, acceptance unverified. No mandatory live graded practical. No packages, repositories, server, credentials or system changes performed. Optional labs only. References reviewed: [Firejail Ubuntu manual](https://manpages.ubuntu.com/manpages/noble/man1/firejail.1.html), [profiles](https://manpages.ubuntu.com/manpages/noble/man5/firejail-profile.5.html), [Firetools](https://manpages.ubuntu.com/manpages/noble/man1/firetools.1.html), [Kasm requirements](https://docs.kasm.com/docs/install/system_requirements), [single server install](https://docs.kasm.com/docs/install/single_server_install), [1.17 guide](https://kasm.com/docs/1.17.0/install/single_server_install.html), [persistence FAQ](https://s3.amazonaws.com/kasm-docs/docs/develop/FAQ.html).

# 08 — VPS Setup

Module 12 | Section 8/22 | December 13, 2026

[Module index](README.md) · [Provisioning plan](Guides/Linode-Provisioning-and-Resource-Planning.md) · [SSH keys](Guides/SSH-Key-Authentication-and-Host-Trust.md) · [Users and permissions](Guides/Linux-Sudo-Users-and-SSH-Permissions.md) · [Commands](Tools/08-VPS-Setup-Commands.md) · [Visual atlas](Assets/08-VPS-Setup.svg) · [Offline tools](Assets/08-VPS-Setup-Interactive.html)

## Objectives
Understand region and resource selection, supported images, Marketplace, root credentials, SSH key creation, public-key authorization, user creation and least privilege. Source is a walkthrough; no explicit graded question or mandatory live task supplied. No new cloud account or paid instance required.

## Provisioning
Akamai Cloud Manager (Linode) offers compute regions, supported Linux images, Marketplace applications and custom/recovery images. Closest region often reduces latency, but routing and workload location matter; consider jurisdiction, provider policy, region support and price. Do not select regions to circumvent rules. Shared CPU suits modest workloads, not every application. The source illustrates Ubuntu 24.04 LTS and Debian-family options; Parrot is Debian-derived. Custom disk image and ISO installation are different workflows; arbitrary ISO upload is not implied by image selection. Marketplace images may deploy services, credentials and extra costs; review provenance, licensing and maintenance. Inspect CPU, memory, storage and transfer needs in an existing local environment before buying. 1024 MB may not suffice for concurrent workloads; actual use and peaks matter.

## SSH and key creation
SSH is an encrypted remote access protocol, normally TCP 22. User authentication and server authentication are separate. A client proves private-key possession by signing protocol data; public key on server verifies it. Private key stays local. Server host key fingerprint must be verified via trusted independent channel before first connection.
Source command:
```bash
ssh-keygen -t ed25519 -f vps-ssh
```

-t selects Ed25519 signature algorithm; -f chooses output path relative to current directory unless absolute. Creates vps-ssh (private) and vps-ssh.pub (public). Choose unique unused path and passphrase; do not overwrite existing key. Passphrase encrypts local private-key file; it is not the server account password. Source output calls the pair RSA and shows sizes inconsistent with typical Ed25519 files; the command explicitly selects Ed25519, so use actual generated output, not screenshot metadata. ls -l vps* lists matching filenames and permissions; cat vps-ssh.pub displays public material only. Never cat, paste or commit private key. Cloud Manager can associate public key with new instance's root account; other accounts need their own authorization.

## Login and account administration
Source initial login uses root password; provider may allow SSH key first and password authentication may be disabled. For an owned server only, use verified address and host key; do not assume password login is enabled. Example placeholders:
```bash
ssh root@SERVER_ADDRESS
```

Root UID 0 has administrative powers. For ordinary work create named account; on Debian/Ubuntu, sudo group typically permits administrative escalation according to sudoers. Source commands:
```bash
adduser trainingadmin
usermod -aG sudo trainingadmin
su - trainingadmin
```

adduser creates user and prompts for account details; usermod -aG appends supplementary group (without -a can replace others); su - opens login shell and home environment. Root may switch without password; ordinary users may require target password. A sudo-enabled user is not root by default but can perform authorized admin actions; run services under separate limited service identities, not necessarily this admin account. Test group membership and sudo capability before ending original working session.

## Public key installation
Source uses mkdir ~/.ssh, echo placeholder > ~/.ssh/authorized_keys and chmod 600. Correctness: directory typically 700, file 600, correct user ownership; > truncates existing authorization list. Never overwrite existing keys. Prefer provider's documented public-key workflow or append a verified public-key line only if absent. Public key line begins ssh-ed25519 and contains key data and optional comment. Placeholder is not actual key. For a new unused account only, see safe append and permissions in guide.
Login syntax with identity option before destination:
```bash
ssh -i /path/to/vps-ssh trainingadmin@SERVER_ADDRESS
```

-i selects private key. Keep original root session and recovery console access until separate new login and sudo are verified. Do not change SSH authentication settings merely for this lesson.

## Status
No explicit question, graded lab or XP value visible in supplied excerpt. No purchase, account signup, SSH connection, user creation, key generation or changes to learner computer performed. All supplemental examples documented only. Next actual Section 9/22.

## References — checked December 13, 2026
- [Akamai Create a Linode](https://techdocs.akamai.com/cloud-computing/docs/create-a-compute-instance)
- [Shared CPU](https://techdocs.akamai.com/cloud-computing/docs/shared-cpu-compute-instances)
- [Images](https://techdocs.akamai.com/cloud-computing/docs/images)
- [SSH keys](https://techdocs.akamai.com/cloud-computing/docs/manage-ssh-keys)
- [Secure a Linode](https://techdocs.akamai.com/cloud-computing/docs/set-up-and-secure-a-compute-instance)
- [OpenSSH ssh](https://man.openbsd.org/ssh), [ssh-keygen](https://man.openbsd.org/ssh-keygen.1), [sshd](https://man.openbsd.org/sshd.8), [sshd_config](https://man.openbsd.org/sshd_config)

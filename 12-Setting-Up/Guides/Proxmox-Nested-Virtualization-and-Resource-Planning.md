# Proxmox, Nested Virtualization and Resource Planning

[Section 3](../03-Virtualization.md)

## Concepts

Proxmox Virtual Environment is a Debian-based server management platform combining KVM virtual machines, LXC containers, software-defined storage and networks. KVM provides Linux kernel virtualization capabilities, usually with QEMU device models. LXC system containers share a kernel; they are not full independent guest kernels. Backup Server and Mail Gateway are separate products. Community software access does not mean enterprise support/subscription services are free.

Nested architecture: physical host → outer hypervisor → Proxmox VM → KVM guest or LXC container. The Proxmox VM needs exposed virtualization extensions to use accelerated inner KVM. LXC has different requirements; nested container behavior can still depend on kernel and security configuration. Installing a management UI is not evidence that inner guests work.

## Optional lab C — Budget before installation

A hypothetical 16 GiB host reserves 6 GiB for Windows and existing workloads, allocates 4 GiB to Proxmox and leaves 6 GiB arithmetic headroom. That 4 GiB includes Proxmox services plus any inner guests; it is not an additional 4 GiB for every nested VM. Example: reserve 2 GiB within Proxmox and assign 1 GiB to a tiny inner guest, leaving 1 GiB inside the outer allocation. Real overhead, disk caching, ballooning and workload pressure can differ. This is arithmetic, not a performance guarantee. On a host with WSL/Docker, measure actual memory use before committing resources. Avoid running multiple heavy guests simultaneously. vCPU counts are not physical-core reservations.

Readiness gate: supported host CPU and firmware; documented outer hypervisor nested support; existing Windows security configuration preserved; free RAM and disk; verified ISO; isolated management access; dedicated guest disk; recovery plan. If any required condition is unknown, use conceptual study only. Do not change Hyper-V, VBS, Memory Integrity, Credential Guard, WSL or Docker settings just for this example.

## Optional lab D — Nested Proxmox installation plan

This is a conditional procedure for an already compatible owned training host, not a required task. Oracle documents nested VT-x/AMD-V settings and Hyper-V operation, but their combination is not guaranteed on every Windows host. Proxmox requires supported nested virtualization for guest KVM. If the option is unavailable, stop and do not force security changes.

1. Visit the official Proxmox downloads page, select VE ISO (not Backup Server or Mail Gateway), record chosen release and verify checksum using trusted published reference.
2. In the outer hypervisor create a new isolated VM named Training-Proxmox. Source suggests 4 GB RAM and 2 CPUs; use this only if host capacity and selected-release requirements permit. Allocate a dedicated disposable virtual disk (for example 32 GiB if sufficient for the chosen release). Never attach a physical host disk.
3. With the VM powered off, check whether supported nested virtualization can be enabled in its processor settings. If not, stop the nested-guest exercise. Record current state.
4. Choose a private host-accessible management network (for example host-only on a compatible VirtualBox setup). NAT alone does not necessarily provide host access to inbound management. Avoid bridging to an organizational network and avoid public port forwarding.
5. Attach ISO and boot graphical installer. Read every screen. Select only the disposable VM disk: installation partitions selected storage and can destroy its existing contents. Review timezone, hostname, IP configuration and credential policy. Choose a unique password and keep it in approved vault; no actual password in notes.
6. Reboot, remove installer media as appropriate, observe console and record private management URL locally. HTTPS management normally uses port 8006. Verify the presented certificate identity through an approved method; don't simply ignore warnings. Authenticate using the configured account and applicable realm (initial local root generally Linux PAM). Keep management interface private.
7. Inspect Datacenter, node, storage, CPU/memory views and VM/container options. No need to create an inner guest until nested capability and remaining resources are verified. If attempting one, use harmless vendor media and a small resource allocation within the existing outer budget.
8. Shut down any inner guests, then shut down Proxmox via supported management controls, then the outer VM. Only remove disposable files after verifying their exact ownership. No physical host changes.

## Read-only diagnostics inside an already installed Proxmox guest

```bash
pveversion
lscpu
free -h
df -h
test -c /dev/kvm && echo "KVM device present"
qm list
pct list
```

pveversion identifies installed VE release; lscpu reports exposed CPU features; free -h reports guest memory; df -h reports mounted filesystem capacity; test -c checks for a character device and && runs echo only when successful. Device presence alone does not prove access or successful acceleration. qm list lists managed VMs; pct list lists managed containers, subject to permissions. A newly installed empty node may list no guests. Missing commands on a normal Linux distro are expected; do not install Proxmox packages there to fill the list.

## Troubleshooting

| Finding | Interpretation | Next step |
|---|---|---|
| Proxmox boots, inner KVM fails | Outer layer may not expose CPU extensions | Review supported nested configuration; do not weaken host security |
| Dashboard unreachable | Wrong address or private network path; NAT may block inbound | Check intended host-only route and displayed management address |
| Certificate warning | Self-signed or untrusted identity | Verify fingerprint/identity by approved method |
| Low available memory | Outer allocation includes inner workload | Reduce concurrent guests; retain host headroom |
| Installer sees unexpected disk | Wrong storage attachment | Stop before installation and review VM settings |
| LXC works but KVM does not | Different kernel/virtualization requirements | Record distinction; not proof full nested KVM works |

## Review and answers

- Why 4 GiB and 2 vCPU? Source lab allocation, not production requirement.
- What is nested virtualization? A virtualized hypervisor hosting another layer of guests.
- Are inner guests separate VirtualBox machines? No, they are managed by Proxmox within its assigned resources.
- Does a management page prove KVM acceleration? No; verify supported guest execution separately.
- Why not disable Hyper-V? Existing WSL, Docker or security features may depend on it, and compatibility is not assured.
- Why use private management access? Reduce exposure of a privileged administrative surface.

## References (checked December 12, 2026)
- [Oracle VirtualBox 7.2 introduction](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Introduction.html)
- [Installation](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html)
- [Guest Additions](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/guestadditions.html)
- [Virtual machine settings](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)
- [Extension pack](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/configuring-virtualbox.html)
- [7.2 change log](https://docs.oracle.com/en/virtualization/virtualbox/7.2/relnotes/ChangeLog.html)
- [VBoxManage](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html)
- [Nested virtualization and Hyper-V](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/AdvancedTopics.html)
- [Oracle licensing FAQ](https://github.com/VirtualBox/virtualbox-website/blob/main/wiki/Licensing_FAQ.md)
- [Proxmox VE overview](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
- [Proxmox requirements](https://www.proxmox.com/en/products/proxmox-virtual-environment/requirements)
- [Proxmox downloads](https://proxmox.com/en/downloads/)
- [Microsoft WSL FAQ](https://learn.microsoft.com/en-us/windows/wsl/faq)
- [WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)

# KVM — Kernel-based Virtual Machine

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. All procedures and expected outputs are unexecuted examples for authorized disposable environments. No purchase or change to the learner's computer is required.

## Definition and operation
KVM is Linux kernel virtualization infrastructure. With supported processor virtualization extensions it exposes /dev/kvm to authorized user-space virtualization software such as QEMU. QEMU provides machine/device models and can also emulate architectures without KVM acceleration. KVM enables a guest kernel to run with controlled hardware access; it does not itself provide all management/UI features. Proxmox uses KVM/QEMU for its full VMs.

## Installation context
On a native supported Linux host, check official distro virtualization packages and CPU/firmware support before installing KVM/QEMU management tools. Proxmox VE includes the relevant virtualization stack, so no separate installation is ordinarily needed. On Windows or WSL, do not assume /dev/kvm or nested CPU support is available. A package install cannot manufacture exposed hardware extensions.

## Read-only verification
```bash
lscpu
test -c /dev/kvm && echo "KVM device present"
ls -l /dev/kvm
command -v qemu-system-x86_64
```

lscpu reports exposed CPU features; test -c checks a character device; && only executes echo on success; ls -l shows permissions if present; command -v checks executable resolution. Absence of device/command is a limitation, not reason to modify host security. Device presence does not prove the current user can open it or launch accelerated guest. In Proxmox use qm list to inspect existing managed VMs.

## Example
On an already compatible Proxmox node, create a benign Linux VM using a verified ISO, private virtual network and dedicated disk. Allocate resources inside node budget. Boot, verify inside guest with uname -r and free -h, shut down normally. If hypervisor reports missing hardware acceleration, stop nested exercise. No need to use emulated mode as a workaround for this lesson.

## Review
KVM vs QEMU: kernel acceleration vs user-space machine/device emulation and management components. KVM vs LXC: separate guest kernel versus shared host kernel. Does CPU marketing name alone prove nested support? No; outer hypervisor, firmware and software stack matter.

## Official references
- [Proxmox VE architecture](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
- [Proxmox hardware requirements](https://www.proxmox.com/en/products/proxmox-virtual-environment/requirements)
- [Linux KVM documentation](https://docs.kernel.org/virt/kvm/index.html)

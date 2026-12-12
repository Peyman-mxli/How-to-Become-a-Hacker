# LXC — Linux Containers

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. All procedures and expected outputs are unexecuted examples for authorized disposable environments. No purchase or change to the learner's computer is required.

## What it is
LXC is a Linux system-container technology. Unlike a full VM, containers share the host Linux kernel but have separated process, filesystem, network and other namespaces with resource controls through cgroups. A system container can resemble a minimal Linux system with init and services. Docker commonly packages individual applications; LXC commonly supports system-like workloads. Both are container approaches, not equivalent to independent guest kernels.

## Setup
On an existing compatible Proxmox VE node, choose a trusted supported container template from approved storage, create CT, choose new ID/name and dedicated root filesystem, use an unprivileged container where suitable, allocate modest CPU/RAM, set private network and unique credentials. Review configuration; avoid device passthrough, privileged mode and host folder mounts. Do not create a container on a production node just for practice. LXC is managed by Proxmox; no separate VirtualBox VM for each container.

## Working example
Proxmox host:
```bash
pct list
pct config 101
```

101 is illustrative; replace it only with ID of a personally created training container. pct list inventories containers; pct config reads selected configuration. Do not inspect unrelated containers.
Inside owned running training container:
```bash
cat /etc/os-release
uname -r
ps -ef
free -h
```

OS metadata describes user-space distribution; uname -r reports shared kernel; ps shows visible process namespace; memory reporting depends on runtime controls. Compare kernel to node; they generally share it. Stop through manager when finished; remove only disposable CT after checking ID, storage and data.

## Security and troubleshooting
A privileged container can expand host impact; don't treat container isolation as absolute. A different distribution user-space cannot supply a different kernel automatically. Unsupported template, mount, cgroup or namespace configuration may fail, especially nested. Do not disable protection to force execution. Limit network and resource permissions. If container works but KVM fails, that does not prove full nested virtualization works.

## Review
Does LXC run its own kernel? Normally no. Can container resources be limited? Yes, via kernel controls subject to configuration. Does Docker replace all LXC use cases? No.

## Official references
- [Proxmox VE](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
- [Proxmox VE container guide](https://pve.proxmox.com/pve-docs/chapter-pct.html)
- [Docker container concepts](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)

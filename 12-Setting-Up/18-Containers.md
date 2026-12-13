# 18 — Containers

Module 12 | Section 18/22 | December 13, 2026

[Module index](README.md) · [Expanded tool library](Section-18-Containers/README.md) · [Commands](Tools/18-Containers-Commands.md) · [Visual atlas](Assets/18-Containers.svg) · [Offline exercises](Assets/18-Containers-Interactive.html)

## Objectives
Explain process isolation, images, reproducible deployment, Linux namespaces and cgroups; distinguish LXC, LXD, Docker, Vagrant and orchestration. Select a safe free-first installation path.

## Containers versus virtual machines
A container is an isolated execution environment for processes, not a conventional VM. Linux containers normally share the kernel of their Linux host; an image supplies userspace files, libraries, binaries and application dependencies. A VM normally boots a separate guest kernel on virtual hardware. On Windows/macOS, Linux container engines commonly run within a Linux VM, so the shared kernel is that VM's Linux kernel, not the Windows/macOS kernel.

| Aspect | VM | Container |
|---|---|---|
| Kernel | Guest kernel | Shared host kernel |
| Packaging | Guest OS and application | Userspace and app |
| Isolation | Hypervisor boundary | Kernel mechanisms |
| Startup | Guest boot | Process startup |
| Resource cost | Usually greater | Usually smaller |

Isolation is not absolute. Namespaces change the visible resource view; cgroups account for and constrain resource use; capabilities, seccomp, LSMs and filesystem permissions add defense. Containers need not use distinct user accounts; user namespaces optionally remap identities. Containers can communicate through authorized networks. An image is a reusable template; a container is an instance, with a writable layer unless restricted. Volumes preserve data outside that layer. Development/test/production can use the same image digest, but external configuration, secrets, architecture and services still affect behavior.

## LXC and LXD
LXC implements OS-level Linux containers using namespaces and cgroups. LXD manages system containers and VMs through a daemon/API and the lxc CLI. It supports image-based provisioning, profiles, storage, networking and fleet management. LXD is not identical to LXC; the lxc CLI for LXD is not the same as standalone lxc-* commands. Docker historically used LXC; modern Docker commonly uses containerd and runc instead. See standalone chapters for conditional installation and lifecycle examples.

## Docker
Docker Engine provides daemon/API/CLI for image and container management. Registry distributes images, build tools create images from Dockerfiles, and the runtime starts processes. Docker Desktop packages additional components and a VM backend on Windows/macOS; WSL2 is the appropriate existing Windows setup for this learner. Docker Engine is open source; Desktop has separate licensing terms. Portability requires compatible kernel/architecture or supported emulation, not literally every OS.

Source Linux commands:
```bash
sudo apt update -y
sudo apt install docker.io -y
```
apt update refreshes package indexes (no upgrade); -y assumes yes where applicable. docker.io is the distribution package, distinct from upstream docker-ce. Prefer reviewing prompts. Do not install a second engine inside WSL when Desktop integration already works.

Source Windows commands:
```powershell
IEX((new-object net.webclient).DownloadString('https://chocolatey.org/install.ps1'))
choco upgrade chocolatey
choco install docker-desktop
```
Historical bootstrap downloads and immediately evaluates remote PowerShell. IEX is Invoke-Expression; New-Object creates WebClient; DownloadString returns script text. Do not run unreviewed remote scripts. Use existing Chocolatey or official installer after reviewing provenance and license. Upgrade changes the package manager; install requests Docker Desktop. No upgrade/reinstall is needed on a working setup.

## Vagrant
Vagrant is infrastructure-as-code for reproducible environments. A Ruby-based Vagrantfile declares box, provider, resources, networking and provisioning. CLI creates, starts, connects to, stops and destroys environments. VirtualBox, Hyper-V and Docker support ships with Vagrant; VMware requires the provider plugin and utility. Docker provider manages containers rather than conventional VM guests. A box is a provider-specific base artifact, not a Docker image in the ordinary VM workflow.

Source Linux:
```bash
sudo apt update -y
sudo apt install virtualbox virtualbox-dkms vagrant
```
VirtualBox is hypervisor software; DKMS builds host kernel modules; vagrant is the CLI. Do not install these packages inside WSL as a routine solution. Native Windows or a suitable full Linux host is appropriate for VirtualBox.
Source Windows:
```powershell
IEX((new-object net.webclient).DownloadString('https://chocolatey.org/install.ps1'))
choco upgrade chocolatey
cinst virtualbox cyg-get vagrant
```
cinst is historical shorthand for choco install. cyg-get relates to Cygwin package management and is not a general prerequisite for Vagrant. Avoid unnecessary software and unreviewed bootstrap; install only needed provider/CLI. Preserve WSL2, Docker Desktop and Windows security.

## Orchestration
Orchestrators schedule workloads across nodes, reconcile desired state, monitor health and scale replicas. Kubernetes is an open-source ecosystem originally developed by Google, not only a Google product. Apache Mesos is historical; the Apache Attic records retirement. Docker Swarm is a Docker-native orchestration mode. Vagrant provisions environments and is not itself a cluster scheduler. The source Swarm diagram illustrates historical Windows nodes, registry and VirtualBox/Vagrant host; do not assume that old topology works unchanged today.

## Professional applications
SaaS deployments can replicate stateless services and use external persistent databases. For a Flask application such as UniTrack, build a reproducible image, run a non-root production WSGI process, keep Supabase credentials in runtime secrets, validate TLS, use health checks and avoid embedding visitor photos or production data. ProTrack-MX can use the same development/testing discipline. No project files changed.

## Security
Use trusted images and digest pinning, scan dependencies, run least-privilege users, avoid privileged mode and Docker socket mounts, restrict ports, separate secrets, enforce resource limits, patch host and images, back up volumes. Container isolation is not a substitute for a VM when strong hostile-workload separation is required.

## Status
No mandatory question or explicit graded practical in supplied lesson. +10 available, not verified earned. Optional practice is documented only. No installation, runtime execution, deployment or project change performed.

## References reviewed
- [Docker Engine Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [Docker Desktop Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [WSL integration](https://docs.docker.com/desktop/features/wsl/)
- [LXD Ubuntu](https://ubuntu.com/server/docs/how-to/containers/lxd-containers/)
- [Vagrant installation](https://developer.hashicorp.com/vagrant/docs/installation)
- [Vagrant providers](https://developer.hashicorp.com/vagrant/docs/providers)
- [Kubernetes concepts](https://kubernetes.io/docs/concepts/)
- [Apache Attic Mesos](https://attic.apache.org/projects/mesos.html)

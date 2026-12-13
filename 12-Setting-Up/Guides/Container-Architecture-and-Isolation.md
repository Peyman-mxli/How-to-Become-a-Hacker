# Architecture and isolation
[Fundamentals](../Section-18-Containers/01-Container-Fundamentals/README.md) · [LXC](../Section-18-Containers/02-LXC/README.md) · [LXD](../Section-18-Containers/03-LXD/README.md)

VMs virtualize hardware and boot guest kernels. Containers isolate processes with shared Linux kernel; system containers provide more complete userspace. Namespaces isolate resource views, cgroups constrain/account resources. Capabilities, seccomp, LSM and filesystem permissions reduce access. Read /proc/self/ns and /proc/self/cgroup for inspection; compare approved container and host, not evidence of perfect isolation. Prefer stronger VM boundaries for hostile workloads. Image layers are not a kernel; orchestration reconciles state but cannot fix all application failures.

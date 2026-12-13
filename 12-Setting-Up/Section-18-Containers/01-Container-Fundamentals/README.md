# Container fundamentals

A process is a running instance of a program; a container groups processes with a constrained resource view. Linux namespaces include PID (process IDs), mount (filesystems), network (interfaces), UTS (hostname), IPC, user and cgroup views. cgroups enforce/account for CPU, memory and other resources; they are not the same as namespaces. Capabilities split root privileges; seccomp filters system calls; AppArmor/SELinux add policy.

```mermaid
flowchart TD
 H[Hardware] --> K[Linux kernel]
 K --> N[Namespaces and cgroups]
 N --> A[App A and libraries]
 N --> B[App B and libraries]
```

## Read-only Linux exercise
```bash
uname -r
ls -l /proc/self/ns
cat /proc/self/cgroup
```
uname -r shows kernel release; ls -l displays symbolic namespace handles; /proc/self identifies current process; cat prints cgroup membership. Example cgroup v2 output 0::/ indicates root membership in that view, not proof of unrestricted host privileges. Compare inside an approved existing container; matching kernel releases suggest shared kernel but do not prove all isolation details. No setup required.

## Review
Image versus container: template versus instance. VM versus container: separate guest kernel versus shared Linux kernel. Why use resource constraints? Limit contention and failure impact. Why not trust containers blindly? Shared kernel, misconfiguration and vulnerable runtime can undermine isolation.

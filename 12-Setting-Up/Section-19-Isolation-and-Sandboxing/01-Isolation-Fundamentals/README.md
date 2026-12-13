# Isolation fundamentals

Isolation is a separation property; sandboxing is a mechanism for constraining execution. A process may see a restricted filesystem, process table, IPC or network namespace. Seccomp filters system calls; capabilities divide privileged operations; AppArmor/SELinux apply policy. These layers complement ordinary permissions. Containers share kernel; VMs generally boot separate guest kernels. Neither is a guarantee of safety.

```mermaid
flowchart LR
 A[Untrusted application] --> P[Sandbox policy]
 P --> B[Allowed resources]
 P -. Denied .-> C[Protected resources]
```

## Exercise
On a supported owned Linux system inspect ls -l /proc/self/ns and cat /proc/self/status. ls -l lists namespace handles; cat prints process metadata. Find Seccomp and CapEff fields. A nonzero Seccomp mode is not proof of a comprehensive policy. Compare an approved sandboxed shell using same commands. Output depends on kernel/configuration.

## Threat model
Protect host data, credentials, other sessions and service availability. Distinguish confidentiality, integrity and availability. Shared clipboard, host mounts, outbound network and display sockets create trust paths. Sandboxing does not prevent a user voluntarily typing a password into a phishing page. Use synthetic test pages and dummy files only.

Review: namespaces change visible resources, seccomp filters syscall operations, a VM adds a different isolation boundary, and policy must be validated for actual application behavior.

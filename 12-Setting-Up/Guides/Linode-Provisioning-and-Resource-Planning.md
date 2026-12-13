# Linode provisioning and resource planning

[Lesson](../08-VPS-Setup.md)

## Components one by one
Region: physical location of compute infrastructure, influences latency, availability and legal requirements. Image: bootable OS disk template; ISO: installation media, distinct from custom disk image. Plan: allocated vCPU, RAM, disk, monthly transfer and price. Shared CPU: scheduled capacity shared with other guests; dedicated CPU plans differ. Marketplace: preconfigured software image or deployment, not proof of secure configuration. Label and tags: organizational identifiers, not secret fields. Root password: privileged account credential. SSH public key: authorizes a corresponding private key. Firewall: separate access control layer. Provider console: recovery path if SSH fails.

## Optional lab A — paper-only provisioning
1. Specify legitimate workload, region and budget. Review provider terms and necessary authorization. No account creation required.
2. Compare supported Ubuntu/Debian images, plan capacity, available region, architecture and license. Source uses Frankfurt and Ubuntu 24.04; not universal recommendation. Custom ISO workflow must be checked separately in current provider docs.
3. Inspect Marketplace application dependencies, maintenance, licenses, ports and fees. A plain supported Linux image is simpler for this learning goal.
4. Choose unique label and plan administrative identity, public-key access, account MFA, host-key verification, firewall and recovery console. Do not submit real credentials to a public repo.
5. Before Create Linode, review final quote and lifecycle. Clicking Create may incur charges; this lab stops before it. Powered-off resources can still cost money.

## Optional lab B — estimate capacity using existing Linux
```bash
free -h
lscpu
df -h .
ps -eo comm,%cpu,%mem --sort=-%mem | head -n 8
```

free -h summarizes RAM; lscpu describes exposed processors; df -h . reports current filesystem capacity; ps selects process command and utilization fields, sorts by memory descending; head limits rows. Actual output varies. These are snapshots, not sustained load measurements. Observe an approved ordinary workload over time, account for OS overhead, peak concurrent use and disk growth. WSL memory and virtualization overhead differ from a VPS; don't treat local readings as cloud benchmarks. No service installed.

## Troubleshooting and review
Unavailable region: check image/plan compatibility. High latency: assess actual approved workload path. Low RAM: reduce workload or revise estimate; do not assume 1 GB fits all. Marketplace service unexpected: review documentation before activation. No purchase needed to learn provisioning.
## References — checked December 13, 2026
- [Akamai Create a Linode](https://techdocs.akamai.com/cloud-computing/docs/create-a-compute-instance)
- [Shared CPU](https://techdocs.akamai.com/cloud-computing/docs/shared-cpu-compute-instances)
- [Images](https://techdocs.akamai.com/cloud-computing/docs/images)
- [SSH keys](https://techdocs.akamai.com/cloud-computing/docs/manage-ssh-keys)
- [Secure a Linode](https://techdocs.akamai.com/cloud-computing/docs/set-up-and-secure-a-compute-instance)
- [OpenSSH ssh](https://man.openbsd.org/ssh), [ssh-keygen](https://man.openbsd.org/ssh-keygen.1), [sshd](https://man.openbsd.org/sshd.8), [sshd_config](https://man.openbsd.org/sshd_config)

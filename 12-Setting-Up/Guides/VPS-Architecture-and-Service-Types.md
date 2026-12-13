# VPS architecture and cloud service types

[Lesson](../07-VPS-Providers.md)

## Physical and virtual components
A data center provides power, cooling, connectivity and physical servers. Hypervisor maps guest vCPU to scheduled physical CPU time, virtual memory to host memory, and virtual devices to storage/network backends. vCPU does not promise a dedicated physical core. Dedicated CPU plans may reserve more predictable CPU capacity but still use shared infrastructure; check terms. Virtual disks may use local SSD or network storage. Public IP provides routing, not an automatic permission or guarantee of inbound reachability; firewall and NAT affect paths. Private IP scopes connectivity within permitted networks. DNS maps names to records, not a firewall. Latency is delay; throughput is actual transfer rate; bandwidth is capacity; transfer allowance counts data over time. 1 GB = 10^9 bytes; 1 GiB = 2^30 bytes.

## Hosting and service models
Shared hosting: provider typically manages OS and runtime, customer controls website/account. VPS: customer often patches OS and applications, provider maintains host hardware/hypervisor. Dedicated server: exclusive physical machine, still subject to network, license and contract. Managed VPS may include extra operational duties; read scope. IaaS gives access to foundational compute/network/storage, PaaS manages more of runtime and platform, SaaS delivers a managed application. Responsibilities depend on actual contract. NIST describes customer OS/application control, not control over underlying cloud infrastructure.

## Optional lab A — observe existing local environment
Linux/WSL:
```bash
cat /etc/os-release
lscpu
free -h
df -h .
ip -br addr
```
cat reads distro data; lscpu displays exposed CPU; free -h shows memory; df -h . reports current filesystem capacity; ip -br addr summarizes network addresses. Expected actual local values, not VPS evidence. Compare conceptually with 2 GB/1 vCPU provider example. WSL uses a managed utility VM and is not a rented VPS. Avoid publishing IPs or private system details. No command run here.

## Optional lab B — responsibility matrix
For a fictional web application, assign physical hardware/hypervisor to provider; guest updates, app credentials, firewall rules, data backups, monitoring and application integrity to customer under unmanaged IaaS. For PaaS, inspect provider platform responsibility before assigning OS maintenance. Record who restores data, how failure is detected and how access is revoked. Never assume the provider backs up application data automatically.

## Review
Is a VDS always bare metal? No. Does a 1 vCPU plan guarantee one physical core? No. Can a VPS have restrictions? Yes. Why distinguish transfer quota and bandwidth? One is volume, the other rate. Can a provider outage affect multiple VPSs? Yes.

## References — checked December 13, 2026
- [NIST IaaS definition](https://csrc.nist.gov/glossary/term/Infrastructure_as_a_Service)
- [Akamai Cloud CPU pricing](https://www.akamai.com/cloud/pricing/cpu)
- [DigitalOcean Droplet pricing](https://www.digitalocean.com/pricing/droplets)
- [DigitalOcean pricing details](https://docs.digitalocean.com/products/droplets/details/pricing/)
- [DigitalOcean security baseline](https://www.digitalocean.com/security/security-best-practices-guide-droplet)
- [Recommended Droplet setup](https://docs.digitalocean.com/products/droplets/getting-started/recommended-droplet-setup/)
- [DigitalOcean acceptable use policy](https://www.digitalocean.com/legal/acceptable-use-policy)
- [DigitalOcean billing support](https://docs.digitalocean.com/support/i-dont-recognize-a-charge-on-my-invoice/)
- [OneHostCloud source-listed website](https://onehostcloud.hosting/) — direct retrieval failed; current pricing not verified.

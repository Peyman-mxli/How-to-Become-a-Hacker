# Linux Containers (LXC)

LXC provides Linux system-container tooling and libraries. A system container may run a full Linux userspace and init system while sharing the host kernel. It is useful for testing distributions and services. It differs from Docker's typical single-application lifecycle.

## Conditional native Ubuntu installation
Use a dedicated supported Linux VM or native host, not the learner's WSL by default.
```bash
cat /etc/os-release
apt-cache policy lxc
apt-get -s install lxc
sudo apt install lxc
lxc-checkconfig
lxc-ls -f
```
Check release and package candidate, simulate dependencies, then install only if approved. lxc-checkconfig inspects kernel support; lxc-ls -f shows containers and state. Expected empty list on clean setup. Missing features or network bridge support require provider-specific diagnosis, not disabling host security.

## Optional isolated lab
```bash
sudo lxc-create -n htb18-lxc -t download -- -d ubuntu -r noble -a amd64
sudo lxc-start -n htb18-lxc -d
sudo lxc-info -n htb18-lxc
sudo lxc-attach -n htb18-lxc -- hostname
sudo lxc-stop -n htb18-lxc
sudo lxc-destroy -n htb18-lxc
```
Use a unique unused name; download template availability and architecture vary. -n name, -t template, -- separates template arguments, -d distro (template) or daemonize (start), -r release, -a architecture. info shows state/PID; attach runs hostname inside container. stop ends runtime; destroy irreversibly deletes this disposable instance; verify name first. Prefer unprivileged LXC configuration for production; this root-managed demonstration is not a hardened deployment recipe. Do not run on shared systems without approval.
Reference: https://linuxcontainers.org/lxc/getting-started/

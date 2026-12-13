# LXD system container manager

LXD provides daemon, API, image servers, profiles, network/storage management and system containers or VMs. The client command lxc talks to LXD; standalone LXC uses commands such as lxc-start. LXD group membership can grant powerful host access.

## Conditional setup on dedicated Ubuntu host
```bash
snap version
snap info lxd
sudo snap install lxd
sudo lxd init
lxc version
lxc list
```
snap info shows tracks; install selected supported track after review. lxd init configures storage/network and may alter host state; review prompts, do not enable remote access unnecessarily. lxc version reports client/server; list shows instances. Use official group-access instructions rather than granting broad permissions routinely. WSL support is not assumed.

## Lifecycle example
```bash
lxc launch ubuntu:24.04 htb18-lxd
lxc list
lxc exec htb18-lxd -- cat /etc/os-release
lxc stop htb18-lxd
lxc delete htb18-lxd
```
launch downloads image if needed and starts instance; ubuntu:24.04 names remote/image alias; exec executes command inside instance; -- ends options; stop shuts down; delete removes only the named disposable instance after confirmation. Check name is unused. Expected Ubuntu userspace and running/stopped state transitions. No actual instance created.

## Troubleshooting
Daemon connection: check service and authorized client permissions. Image failure: check alias and network. Storage/bridge failure: inspect initialization and available capacity. Do not enable privileged containers or nesting unless genuinely necessary and approved. LXD clustering is an advanced topic, not required here.
References: https://canonical.com/lxd/install and https://ubuntu.com/server/docs/how-to/containers/lxd-containers/

# Section 4 — Linux setup command reference

[Lesson](../04-Linux.md) · [Tool catalog](04-Linux-Security-Tool-Catalog.md)

| Command / token | Meaning |
|---|---|
| cat /etc/os-release | Read distro metadata |
| uname -m / -r | CPU architecture / kernel release |
| lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS | Device hierarchy and fields |
| findmnt / | Root filesystem mount |
| swapon --show | Active swap |
| pvs / vgs / lvs | LVM metadata; appropriate permissions needed |
| cryptsetup status MAPPING_NAME | Inspect exact known mapping |
| cat /etc/apt/sources.list.d/parrot.list | Read Parrot source list |
| pipe | Transfer stdout |
| grep -v "#" | Exclude lines containing # anywhere |
| sudo | Authorized privilege elevation |
| apt update | Refresh indexes |
| apt full-upgrade | Upgrade with possible removals |
| apt autoremove | Remove unused automatic dependencies |
| apt autoclean | Remove obsolete cached archives |
| -y | Assume ordinary confirmations |
| && | Continue only after preceding success |
| apt-cache policy NAME | Inspect package candidate/version |
| apt-get -s install NAME | Simulate installation |
| apt-get -s autoremove | Preview cleanup |
| dpkg -l | Package state, ii installed, rc residual configuration |
| dpkg --audit | Check incomplete package state |
| apt-get check | Dependency consistency |
| apt purge NAME | Remove named package and package-managed config |
| $(command) | Command substitution |
| tr "\n" " " | Translate newlines to spaces |
| mapfile -t packages | Read lines into Bash array |
| git clone URL | Checkout repository, not execute |
| git -C PATH log -1 --oneline | Inspect latest revision |
| ls -l | Entry type, permissions, owner/group, size, time and name |

All examples unexecuted. Use actual supported distro, verified source and package simulations. Never mix repositories or erase host disks. No blind cleanup.

[Debian APT](https://manpages.debian.org/trixie/apt/apt.8.en.html) · [apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) · [Parrot software management](https://parrotsec.org/docs/configuration/parrot-software-management/) · [Git](https://git-scm.com/docs/git-clone)

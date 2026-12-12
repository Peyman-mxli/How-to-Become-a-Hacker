# APT, Git and reproducible Linux setup

[Lesson](../04-Linux.md) · [Tool catalog](../Tools/04-Linux-Security-Tool-Catalog.md)

APT validates repository metadata and resolves dependencies; dpkg installs/configures local .deb archives. Executable names can differ from packages. Never mix Ubuntu, Kali and Parrot repositories. Parrot 7 uses Echo, not the historical Lory/rolling examples in the lesson.

## Read-only inventory

```bash
cat /etc/os-release
apt-cache policy git vim tmux
apt list --upgradable
dpkg --audit
apt-get check
```

cat reads distro metadata; policy shows installed and candidate versions; list --upgradable uses existing metadata; audit checks partial package states; check tests dependency consistency. No output from audit is encouraging but not proof applications work. Some checks need cache permissions. Never run concurrent package managers.

| Command | Meaning |
|---|---|
| sudo apt update | Refresh indexes, not installed packages |
| apt-get -s upgrade | Simulate upgrades |
| apt-get -s dist-upgrade | Preview changes including removals |
| sudo apt upgrade | Apply ordinary upgrades |
| sudo apt full-upgrade | May remove packages to resolve dependencies |
| apt-get -s autoremove | Preview removal of unused automatic dependencies |
| sudo apt autoclean | Delete obsolete cached archives |
| sudo apt purge NAME | Remove package and package-managed config |
| sudo parrot-upgrade | Official Parrot update wrapper, not Ubuntu command |

-y assumes ordinary confirmations; && continues only after zero exit status. Earlier changes are not rolled back. Review proposed removals first.

## Optional lab D — package list simulation

```bash
root=$(mktemp -d) || exit 1
printf '%s\n' git vim tmux > "$root/tools.list"
mapfile -t packages < "$root/tools.list"
printf 'Candidate: %s\n' "${packages[@]}"
apt-get -s install "${packages[@]}"
```

mktemp makes a unique folder; printf writes one line per name; mapfile -t loads a Bash array without newline delimiters; quoted array expansion preserves argument boundaries; -s simulates. Expected: three candidate names and resolver plan, perhaps already installed. Source cat/tr/command substitution is fragile because unquoted output is split and glob-expanded. Reject unknown entries and options in any external inventory. Remove the reviewed scratch file and empty folder only. No actual installation.

## Optional lab E — Git clone a benign documentation repository

```bash
root=$(mktemp -d) || exit 1
git clone https://github.com/Peyman-mxli/How-to-Become-a-Hacker.git "$root/portfolio"
git -C "$root/portfolio" status --short
git -C "$root/portfolio" log -1 --oneline
ls -l "$root/portfolio"
```

Requires approved internet and Git. clone retrieves objects and checks out a working tree; -C selects directory; status --short reports changes; log -1 --oneline prints latest revision; ls -l shows file type, permissions, link count, owner/group, size, timestamp, name. Expected clean status and actual revision, not fixed hash. Source demonstrates PEASS-ng, a Linux/Windows privilege-assessment suite. Downloading is not executing; review provenance, license, revision and code. No external assessment scripts run here. Retain disposable clone or use approved exact workspace cleanup.

## Prior WSL VirtualBox attempt
Screenshot showed dpkg failure processing virtualbox-ext-pack and later purge returned to shell with missing-vboxusers warning. Complete removal unverified; suggested dpkg -l | grep -i virtualbox result not supplied. Audit state and preview autoremove only if desired. Avoid blind removal of compilers, headers or shared dependencies. No Windows setting changes.

## Review
Update vs upgrade: index refresh vs package changes. Purge vs autoremove: selected package/config vs unused automatic dependencies. Clone vs execution: retrieving vs running. Simulations show planned changes, not proof of success. Labs unexecuted.

## References
[Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/), [Debian apt](https://manpages.debian.org/trixie/apt/apt.8.en.html), [apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html), [dpkg](https://manpages.debian.org/unstable/dpkg/dpkg.1.en.html), [Git clone](https://git-scm.com/docs/git-clone). Reviewed December 12, 2026.

# Docker Desktop on Windows 11 and WSL2

Docker Desktop runs Linux containers in a Linux environment managed by Desktop. WSL integration gives the distro access to Desktop's engine. It is not a separate native Windows Linux kernel. Windows containers are a distinct mode with compatibility rules.

## Existing setup first
In PowerShell:
```powershell
wsl -l -v
docker version
docker context ls
docker compose version
```
wsl lists distros and version; docker version shows client/server; context ls identifies endpoints; compose version checks plugin. In Ubuntu WSL repeat docker version. If server responds, no reinstall. If not, start Desktop and check Settings > Resources > WSL Integration for Ubuntu and Linux container mode. Do not remove working distributions, turn off Hyper-V/security or install a competing daemon.

## New installation only when absent
Review official Windows requirements and Desktop license. Personal/education and qualifying small-business use may be free; larger enterprises/government can require paid licensing. Download verified installer from Docker, choose WSL2 backend, start Desktop and enable approved integration. Existing Chocolatey alternative: choco install docker-desktop after reviewing package. Source IEX bootstrap executes remote code; avoid. choco upgrade chocolatey changes package manager; unnecessary for healthy install. No actual installation performed.

## Test and troubleshoot
docker run --rm hello-world is optional and pulls image. If CLI exists but server unavailable, verify Desktop running/context/integration. If WSL commands fail, inspect wsl -l -v; do not reset Docker data. If virtualization unavailable, consult official hardware/Windows requirements; preserve existing security. Use docker system df to inspect disk consumption; do not run destructive system prune. Desktop settings can allocate resources; avoid excessive RAM on learner's 16GB machine.
References: https://docs.docker.com/desktop/setup/install/windows-install/ and https://docs.docker.com/desktop/features/wsl/ and https://docs.docker.com/subscription/desktop-license/

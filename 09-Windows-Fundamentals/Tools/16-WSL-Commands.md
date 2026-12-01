# WSL command reference

[Lesson](../12-Windows-Subsystem-for-Linux.md) · [Microsoft commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)

PowerShell:
~~~powershell
wsl --list --verbose
wsl --status
wsl --version
wsl --help
wsl uname -a
wsl ls /
wsl cat /etc/os-release
~~~
-l -v lists distributions, state, WSL generation; star default. --version reports WSL components if supported. wsl launches default distro; wsl -d Ubuntu-24.04 only if exact listed name. Legacy bash.exe is historical. No install required. Historical optional feature and modern wsl --install documented in lesson for reference only.

Inside Bash:
~~~bash
uname -a
uname -r
cat /etc/os-release
pwd
whoami
ls -la /
ls /mnt
ip -br addr
ip route
command -v grep sed awk curl ssh
~~~
-a all uname information, -r kernel release. /etc/os-release distro info. ip -br addr concise addresses, ip route routing table. command -v checks available tools. ls -la long listing including hidden entries. exit returns from shell, not necessarily stopping distro. wsl --shutdown stops all distributions and managed VM and may interrupt Docker or lab work; no reason to use here. wsl --unregister deletes the distro and data; never use for this lesson. No actual commands or network changes made.

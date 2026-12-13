# All 16 Windows automation-list entries

[Section 5](../05-Windows.md)

These correspond to the source's 16 package IDs, not mandatory installs. Verify current candidate, publisher, licensing and dependencies. Individual release details were not independently audited; use links for further research. No actual host commands run.

## 1. WSL2
**What and why:** Managed Linux kernel environment.

**Installation:** Official WSL install; skip existing distro. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** wsl --list --verbose. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://learn.microsoft.com/windows/wsl/install)

## 2. Python
**What and why:** Interpreter and automation language.

**Installation:** Official Windows installer or reviewed python package; venv for dependencies. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** python --version. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://www.python.org/downloads/windows/)

## 3. Git
**What and why:** Distributed version control.

**Installation:** Official Git for Windows or reviewed git package. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** git --version. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://git-scm.com/download/win)

## 4. VS Code
**What and why:** Code editor and debugger.

**Installation:** Official installer or reviewed vscode package; review extensions. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** code --version. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://code.visualstudio.com/docs/setup/windows)

## 5. OpenSSH
**What and why:** Encrypted remote shell client/server.

**Installation:** Optional Features client if absent; no server needed for client use. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** ssh -V. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse)

## 6. OpenVPN
**What and why:** VPN client and protocol implementation.

**Installation:** Official client; only approved profiles; protect keys. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** Get-Command openvpn -ErrorAction SilentlyContinue. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://openvpn.net/community-downloads/)

## 7. Netcat
**What and why:** Network byte-stream utility.

**Installation:** Vetted implementation or Ncat in official Nmap bundle. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** Get-Command nc -ErrorAction SilentlyContinue. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://nmap.org/ncat/)

## 8. Nmap
**What and why:** Authorized network inventory.

**Installation:** Official Windows installer; review driver options. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** nmap --version. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://nmap.org/download.html)

## 9. Wireshark
**What and why:** Packet protocol analyzer.

**Installation:** Official Windows installer; use approved synthetic captures. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** Get-Command wireshark -ErrorAction SilentlyContinue. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://www.wireshark.org/download.html)

## 10. Burp Suite Community
**What and why:** HTTP testing proxy and request inspector.

**Installation:** Official Community installer; no CA trust change or active scan required. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** GUI Help/About. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://portswigger.net/burp/communitydownload)

## 11. HeidiSQL
**What and why:** Database GUI client.

**Installation:** Official installer; use only owned synthetic data. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** GUI About. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://www.heidisql.com/download.php)

## 12. Sysinternals
**What and why:** Windows diagnostic utility suite.

**Installation:** Official Microsoft distribution; verify signatures. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** Get-Command procexp -ErrorAction SilentlyContinue. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://learn.microsoft.com/en-us/sysinternals/downloads/)

## 13. PuTTY
**What and why:** SSH and terminal client.

**Installation:** Official installer; verify server identity. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** Get-Command putty -ErrorAction SilentlyContinue. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.html)

## 14. Go
**What and why:** Compiled language and toolchain.

**Installation:** Official MSI or reviewed golang package. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** go version. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://go.dev/doc/install)

## 15. Neo4j Community
**What and why:** Graph database.

**Installation:** Official distribution; check JDK compatibility and license; no public listener. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** GUI/version information. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://neo4j.com/docs/operations-manual/current/installation/)

## 16. OpenJDK
**What and why:** Open-source Java development kit.

**Installation:** Choose supported distribution matching application requirements. If Chocolatey is installed, inspect the actual package with choco info before using choco install for the approved ID. Skip installed tools.

**First check:** java -version; javac -version. This is a local version/availability or GUI check, not proof of operational readiness. Record result and inspect official documentation before changes.

[Official reference](https://learn.microsoft.com/en-us/java/openjdk/download)

## Other components
Windows Terminal hosts shells; Chocolatey manages packages; PSWindowsUpdate is a third-party module; Microsoft Defender protects the endpoint. Visual Studio is a full IDE; Windows SDK provides APIs/headers/tooling; VS Code is a separate lightweight editor. Microsoft Update Catalog supplies applicable updates. Rufus writes boot media; historical MediaCreationTool.bat and HeiDoc are source-listed third-party tools, not verified current media sources. Use official Microsoft media.

[Linux tool library](../Section-04-Linux-Tools/README.md) expands Git, Python, Netcat/Ncat, Nmap and Wireshark with local lab examples.

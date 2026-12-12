# All 29 Section 4 tool entries explained

[Lesson](../04-Linux.md) · [Complete individual tool training library](../Section-04-Linux-Tools/README.md) · [APT guide](../Guides/APT-Git-and-Reproducible-Linux-Setup.md)

The source inventory is not an installation mandate. Examples are local version/help checks and concepts, not live assessments. Names may refer to binaries, packages or data sets; actual availability and release options vary. Each section uses approved owned systems only. Individual tool flags have not been runtime-tested.

## 1. netcat
**Definition:** Network byte-stream utility (nc); variants differ.

**Purpose:** Approved transport diagnostics; package may be netcat-openbsd.

**First check:** nc -h.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 2. ncat
**Definition:** Nmap network transport utility.

**Purpose:** Approved client/server diagnostics.

**First check:** ncat --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 3. nmap
**Definition:** Network mapper.

**Purpose:** Authorized service inventory.

**First check:** nmap --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 4. wireshark
**Definition:** Graphical packet analyzer.

**Purpose:** Analyze approved saved captures.

**First check:** wireshark --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 5. tcpdump
**Definition:** CLI packet analyzer.

**Purpose:** Review approved capture files; live capture can expose private traffic.

**First check:** tcpdump --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 6. hashcat
**Definition:** Offline password recovery/audit tool.

**Purpose:** Understand hash storage and password policy risk.

**First check:** hashcat --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 7. ffuf
**Definition:** HTTP fuzzing utility.

**Purpose:** Authorized input/path coverage checks.

**First check:** ffuf -V.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 8. gobuster
**Definition:** Discovery utility.

**Purpose:** Scoped web content and DNS discovery.

**First check:** gobuster --help.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 9. hydra
**Definition:** Authentication auditing utility.

**Purpose:** Study rate limiting and lockouts in approved environments; no login attempts.

**First check:** hydra -h.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 10. zaproxy
**Definition:** ZAP web testing proxy.

**Purpose:** Inspect approved application HTTP traffic.

**First check:** GUI Help/About.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 11. proxychains
**Definition:** Proxy-routing wrapper.

**Purpose:** Route supported applications via configured proxies; no anonymity guarantee.

**First check:** Inspect local help; executable name varies.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 12. sqlmap
**Definition:** SQL injection assessment automation.

**Purpose:** Understand injection and parameterized-query defenses.

**First check:** sqlmap --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 13. radare2
**Definition:** Binary analysis framework.

**Purpose:** Review owned benign binaries.

**First check:** r2 -v.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 14. metasploit-framework
**Definition:** Modular security assessment framework.

**Purpose:** Understand module lifecycle and approved assessment validation.

**First check:** Inspect installed package metadata; no attack modules.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 15. python2.7
**Definition:** Legacy Python runtime.

**Purpose:** Historical compatibility; unsupported since January 2020.

**First check:** If already installed, python2.7 --version; do not install.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 16. python3
**Definition:** Python 3 interpreter.

**Purpose:** Automation and structured data.

**First check:** python3 --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 17. spiderfoot
**Definition:** OSINT automation framework.

**Purpose:** Approved public-information analysis; privacy review needed.

**First check:** Inspect official docs and package metadata.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 18. theharvester
**Definition:** OSINT collection utility.

**Purpose:** Approved organizational exposure research.

**First check:** Inspect local help.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 19. remmina
**Definition:** Graphical remote desktop client.

**Purpose:** Approved RDP/SSH/VNC connections.

**First check:** remmina --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 20. xfreerdp
**Definition:** FreeRDP X11 client.

**Purpose:** Approved Windows remote desktop; binary name varies.

**First check:** command -v xfreerdp; command -v xfreerdp3.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 21. rdesktop
**Definition:** Legacy RDP client.

**Purpose:** Historical interoperability; prefer supported alternatives.

**First check:** Inspect local docs.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 22. crackmapexec
**Definition:** Historical enterprise network assessment framework.

**Purpose:** Protocol security concepts; NetExec maintained successor.

**First check:** Inspect package inventory only.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 23. exiftool
**Definition:** Metadata reader/editor.

**Purpose:** Inspect owned file metadata; location/author may be sensitive.

**First check:** exiftool -ver.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 24. curl
**Definition:** URL transfer client.

**Purpose:** Approved HTTP request/response inspection.

**First check:** curl --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 25. seclists
**Definition:** Security assessment test-data collection.

**Purpose:** Understand wordlist provenance; not a credential-guessing exercise.

**First check:** Inspect package metadata.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 26. testssl.sh
**Definition:** TLS configuration assessment script.

**Purpose:** Understand certificates, protocol versions and cipher configuration.

**First check:** Inspect README/version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 27. git
**Definition:** Distributed version control.

**Purpose:** Review revisions and provenance.

**First check:** git --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 28. vim
**Definition:** Modal text editor.

**Purpose:** Edit training files and configuration.

**First check:** vim --version.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## 29. tmux
**Definition:** Terminal multiplexer.

**Purpose:** Organize shell windows and panes.

**First check:** tmux -V.

**Setup:** Verify the official project and actual distro package using apt-cache policy; preview installation with apt-get -s install for a reviewed package name. Install only if necessary; skip legacy unsupported tools. See current tool docs for supported versions and flags.

## Harmless practice
Python: python3 -c 'print("Training ready")' emits fixed text. Vim: open a dedicated scratch file, press i, enter a synthetic note, Escape, :wq saves and exits. Git: clone reviewed public documentation and inspect revision. curl --version checks local software without requesting a remote endpoint. Packet analyzers can use approved synthetic capture files. Never publish secrets or private traffic.

## References
[Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/), [APT](https://manpages.debian.org/trixie/apt/apt.8.en.html), [Python 2 sunset](https://www.python.org/doc/sunset-python-2/), [NetExec history](https://github.com/Pennyw0rth/NetExec/blob/main/README.md). Individual project release details were not independently audited; check official current documentation. No tool installed or executed for Section 4.

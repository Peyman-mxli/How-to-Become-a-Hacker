# Kasm Workspaces — server deployment guide

Kasm streams isolated application/desktop sessions over HTTPS. A browser client connects to web services, manager allocates session to an agent, agent starts container, streaming path carries display/input. Database and Redis support platform state. Single-server deployment combines services; multi-server separates roles.

## Planning
Kasm 1.17 official minimum 2 CPU cores, 4 GB RAM, 50 GB SSD; individual sessions require extra resources (default image configuration in cited 1.17 docs 2768 MB and 2 cores). Verify current release requirements, architecture, disk layout, swap and license. Dedicated supported Linux VM/bare metal preferred; vendor discourages WSL and LXC. Do not install on existing Docker Desktop, production server or UniTrack host. Free/community terms and limits depend on edition; review license, no paid infrastructure needed for lesson.

## Conditional installation
Use a private temporary directory on dedicated test server. Read current official single-server guide and download supported archive, verify vendor-published checksum where available and provenance. Historical source filename:
```bash
workdir=$(mktemp -d)
cd "$workdir"
curl -fLO https://kasm-static-content.s3.amazonaws.com/kasm_release_1.17.0.bbc15c.tar.gz
tar -tf kasm_release_1.17.0.bbc15c.tar.gz
tar -xf kasm_release_1.17.0.bbc15c.tar.gz
```
mktemp -d creates private directory; curl -f fails on HTTP errors, -L follows redirects, -O remote filename; tar -t lists, -x extracts, -f archive. Historical URL not re-downloaded or checksum verified here. Substitute current official artifact; inspect archive paths before extracting and script before root execution. Only after verifying release and dedicated host:
```bash
sudo bash kasm_release/install.sh
```
Installer can change Docker, network, storage and swap settings. Review EULA, prompts and port conflicts. Store generated admin/user passwords, database/Redis credentials and manager/registration tokens in private vault. Never copy them to GitHub.

## Validation
Open https://SERVER in approved network; localhost is valid only on same server or correctly forwarded connection. Default HTTPS port 443. Verify certificate identity, configure trusted TLS for ongoing use. Log in with generated admin account, change credentials according to vendor guidance, inspect dashboard, users, failed logins, agent status and image usage. Use separate ordinary user for sessions. No server installed.

## Troubleshooting / removal
Check free disk, memory, Docker availability, port conflicts and vendor service logs; redact secrets. Do not run destructive Docker prune or reset. For disposable dedicated VM, close sessions and remove the VM only after confirming no needed data. For existing server follow version-specific official uninstall instructions and backup policy.
References: https://docs.kasm.com/docs/install/system_requirements ; https://docs.kasm.com/docs/install/single_server_install ; https://kasm.com/docs/1.17.0/install/single_server_install.html

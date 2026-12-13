# RustDesk — remote support from fundamentals to deployment

RustDesk uses its own remote-control system, not ordinary RDP. Peers register with rendezvous infrastructure and may connect directly or through a relay. The hbbs service handles ID/rendezvous; hbbr relays traffic when needed. End-to-end encryption uses NaCl-based cryptography; authorization, endpoint trust and correct server configuration remain necessary.

```mermaid
flowchart TD
 A[Controller] --> S[hbbs rendezvous]
 B[Remote endpoint] --> S
 A <-->|Direct encrypted session if possible| B
 A <--> R[hbbr relay if needed]
 R <--> B
```

## Install on Windows
Download only from https://rustdesk.com/ or its official release repository. Select architecture, verify publisher/provenance and published hashes where available. Launch portable client for a temporary supported session or use the official installer if service functionality is genuinely needed. Follow UAC prompts locally; do not bypass security controls. Both devices require compatible clients.

## Install on Debian/Ubuntu
```bash
cd ~/Downloads
dpkg --print-architecture
ls -l rustdesk*.deb
dpkg-deb -I ./rustdesk-1.3.9-x86_64.deb
sudo apt install ./rustdesk-1.3.9-x86_64.deb
rustdesk
```
cd changes directory; architecture identifies package platform; ls lists candidate files; dpkg-deb -I inspects metadata (not a signature verification); apt install ./ installs a local file with dependencies; rustdesk launches the application. The 1.3.9 file is historical; substitute exact verified filename. -y in the course auto-confirms prompts; prefer reviewing them. Native Linux desktop or Windows is generally preferable to WSL for desktop capture. Wayland permissions and UAC can limit capture/control.

## Consensual session
On owned endpoint B open RustDesk, share its ID and temporary password securely or approve the prompt. On A enter B's ID and connect. Verify correct desktop; test a harmless application such as Notepad with explicit permission. Disconnect both sides and invalidate temporary access as appropriate. Never publish real IDs/passwords. Illustrative ID: 123 456 789, not a real target to contact.

## Features and controls
| Feature | Example | Safety |
|---|---|---|
| File transfer | Send synthetic support report | Verify recipient and file |
| Clipboard | Copy harmless text | Disable for sensitive content |
| Multiple monitors | Switch displays | Respect private windows |
| Recording | Document support | Obtain consent and set retention |
| Chat | Explain requested action | No passwords in chat |
| TCP tunneling | Approved internal support workflow | Restrict to authorized service and policy |
| Unattended access | Managed owned workstation | Explicit permission, unique secret, revoke when finished |
| Self-hosting | Organization-controlled rendezvous/relay | Patch, monitor and secure keys |

## Self-hosted deployment planning
The OSS server can be hosted without a paid software subscription; infrastructure may cost money. Read official installation guide and choose supported Docker or native package on an owned server. Plan DNS, TLS where applicable, firewall scope, backups and updates. Deploy hbbs/hbbr using reviewed official instructions; configure both clients under Settings > Network with ID server, public server key and relay settings as required. Verify both peers register and connect under approved policy. Do not publish private server keys or open broad firewall rules. No actual server is needed for this lesson. Permanent passwords and installed service may enable unattended access, so user interaction is not universally required.

## Troubleshooting and cleanup
Offline peer: verify running client/network. Relay failure: inspect approved server status and firewall. Black screen: platform capture permissions. UAC restriction: local administrator approval. Failed authentication: verify consent and current credentials. Close sessions, remove unnecessary permanent access and service only if installed for practice. Review official uninstall instructions for platform.
References: [client](https://rustdesk.com/docs/en/client/), [server OSS](https://rustdesk.com/docs/en/self-host/rustdesk-server-oss/install/), [configuration](https://rustdesk.com/docs/en/self-host/client-configuration/), [advanced settings](https://rustdesk.com/docs/en/self-host/client-configuration/advanced-settings/).

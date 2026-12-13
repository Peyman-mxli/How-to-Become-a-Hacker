# Remote browser isolation and session policy

RBI separates website execution from the endpoint by running the browser remotely and delivering a rendered/streamed interface. This reduces direct exposure but shifts trust to remote service and policy. Kasm uses containerized workspaces for supported applications. TLS protects transport; it does not make a website trustworthy.

```mermaid
flowchart LR
 U[Local browser] -->|HTTPS input/display| K[Kasm gateway]
 K --> C[Remote browser container]
 C --> W[Approved web destination]
```

## Professional policy example
Use named users, least-privilege groups, trusted images, patched server, restricted egress, no unnecessary host mounts, limited clipboard/upload/download, session timeouts and monitored logs. A finance employee receives a suspicious message: report it, do not click it; trained analysts use authorized isolated environments and synthetic examples for training. RBI does not stop phishing if credentials are entered.

## Persistence model
Ephemeral container layer can be deleted at session teardown. Persistent profiles, shared volumes, exported downloads, remote service logs, user account sync and backups may remain. Disconnect is not necessarily delete. Verify actual session deletion, configured persistence and retention. No claim of guaranteed anonymity or no tracking.

## Optional tabletop
Classify four cases: offline untrusted document (restricted sandbox or stronger VM), routine remote browser (RBI with policy), sensitive production secret (never enter untrusted session), hostile code (dedicated hardened lab with stronger boundary). Record assumptions and residual risks. No real suspicious link or malware required.
References: https://kasmweb.com/docs/latest/guide/browser_isolation.html ; https://s3.amazonaws.com/kasm-docs/docs/develop/FAQ.html

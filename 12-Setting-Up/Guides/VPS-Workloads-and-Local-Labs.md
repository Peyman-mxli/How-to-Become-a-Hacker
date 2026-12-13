# Twelve VPS workloads — definitions, setup and examples

[Lesson](../07-VPS-Providers.md)

These are the twelve source uses, not instructions to deploy all of them. No external infrastructure required. Use supported owned environments and no unnecessary public listeners.

## 1. Web server
Serves HTTP requests; may provide static files or forward requests to an application. Examples Nginx/Apache. For a benign local example use the Python fixture below. Production requires supported server, TLS, firewall, logging and backups; Python development server is not a production server.

## 2. LAMP / XAMPP
LAMP = Linux, Apache, MySQL (or compatible database), PHP (historically Perl/Python variants). XAMPP packages Apache, MariaDB, PHP and Perl for development on multiple platforms; X stands for cross-platform. Browser → web server → PHP/application → database. Install only needed components from trusted distro/vendor and keep dev stack local. Do not expose default development dashboards or database ports. Practice architecture by drawing a browser, app and database; no stack install needed.

## 3. Mail server
SMTP transports mail; IMAP/POP retrieve messages. Mail delivery involves DNS MX, SPF, DKIM, DMARC, TLS, spam prevention and reputation. Providers may restrict SMTP. Use fictional local mail workflow or approved existing test service; no production MX edits or public relay. A VPS is not sufficient proof mail delivery will work.

## 4. DNS server
Authoritative server publishes zone records; recursive resolver looks up records for clients. A/AAAA map names to IPv4/IPv6, CNAME aliases, MX mail routes, TXT text policy metadata. Exercise: explain a fictional A record for example.invalid using documentation address 192.0.2.10, not a live DNS change. Public recursive resolvers require careful controls; never expose an open resolver for practice.

## 5. Development server
Hosts isolated development builds and tests. Use supported Python/Node runtime and project dependency environment. Example local server below. Do not expose debug endpoints, secrets or real customer data. Separate production from development.

## 6. Proxy server
An intermediary forwards approved requests. A forward proxy represents clients; reverse proxy accepts requests for upstream applications. Uses include routing, access policy and TLS termination. Draw client → reverse proxy → owned app. No proxy deployment, external routing or bypass of access controls needed. A proxy does not guarantee anonymity.

## 7. Test server
A staging or test system validates changes before release. Use synthetic data, separate credentials, restricted network and versioned configurations. Example: test expected HTTP status of the local fixture; production data must not be copied blindly.

## 8. Code repository
Version control stores revision history. Git can operate without hosting; hosted repositories add collaboration and access control. Example in new empty scratch directory: git init, git status. Record changes locally; never publish secrets. Existing GitHub suffices for documentation; no paid VPS required.

## 9. Penetration testing
Authorized security assessment using defined scope, written consent, timing and reporting. Provider policy must also permit the activity. Exercise: draft fictional scope with owner, permitted assets, stop conditions, contacts and evidence handling. No VPS-based scans, exploit or credential testing here.

## 10. VPN
Virtual Private Network creates an authenticated encrypted tunnel between authorized endpoints. OpenVPN and WireGuard are examples. A VPN is not blanket permission to access systems and routing policies matter. Draw approved client → encrypted tunnel → permitted private network. Existing assigned HTB VPN can be used according to its own instructions; no new VPN server or changes required.

## 11. Gaming server
Hosts game sessions, coordinates game state and client connections. Requirements depend on game, player count, CPU/memory, latency, supported OS/license and network policy. Exercise: compare fictional CPU/RAM load at different player counts; no game server or ports opened.

## 12. C2 server
Command and Control is a communication infrastructure through which a controller directs connected agents. In cybersecurity it commonly describes malicious control channels; defenders monitor anomalous connections, authentication, egress and endpoint events. Use a fictional log: timestamp, source asset, destination category, recurring connection indicator, analyst confidence, response owner. Investigate indicators in context; recurrence alone is not proof of compromise. No operational C2 infrastructure, agent, payload or covert channel configured.

## Optional lab C — local HTTP fixture
In terminal A, use a new empty folder:
```bash
root=$(mktemp -d) || exit 1
cd "$root" || exit 1
printf '%s\n' 'Local VPS learning example' > index.html
python3 -m http.server 8765 --bind 127.0.0.1
```
In terminal B (same environment):
```bash
curl -i --max-time 5 http://127.0.0.1:8765/
```
mktemp creates isolated folder; printf writes synthetic text; --bind restricts service to loopback; -i includes HTTP headers; --max-time limits duration. Expected HTTP 200 and fixed text if available. Stop server Ctrl+C; inspect and delete only known training file and empty directory. If port occupied, choose another unused port in both commands. No execution or external service. Python fixture is a demonstration, not production hosting.

## References
[Python HTTP server](https://docs.python.org/3/library/http.server.html), [Apache Friends XAMPP](https://www.apachefriends.org/), [Git documentation](https://git-scm.com/docs), [DigitalOcean AUP](https://www.digitalocean.com/legal/acceptable-use-policy). Additional project links are further reading; no individual stack installed.

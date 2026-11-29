# 08 — Web Enumeration

Source: learner-supplied HTB Getting Started Section 8/23. Independent explanations, source examples labeled historical, technical clarifications and official references. +10 lesson and +20 required question displayed. Assigned target supplied by learner; temporary endpoint omitted from public notes. Learner subsequently retrieved the flag; no live request, scan, login, install or project modification performed by assistant. Previous section all three answers verified, platform acceptance not separately supplied. Authorized training target only.

![Original web enumeration visual atlas](Assets/08-Web-Enumeration.svg)

[Offline HTTP status explorer](Assets/08-Web-Enumeration-Interactive.html) — download and open locally. No network access. Original conceptual visual recreations, not copied screenshots.

## 1. Web enumeration
Discover HTTP/HTTPS services, directories, files, DNS records, virtual hosts, technology, headers, certificate metadata and publicly delivered source; then review evidence for potential weaknesses. Discovery is not proof of vulnerability. Conventional ports 80/443, custom ports possible. Multiple apps may share server. Proper enumeration particularly relevant when other services are limited/patched. 

## 2. Gobuster reference

Gobuster is Go-based wordlist discovery. dir files/directories, dns subdomains, vhost virtual hosts, s3 public bucket name discovery, fuzz custom requests depending on installed release. Historical v3.0.1 source used dir, -u URL, -w wordlist, 10 threads, 10s timeout, user agent gobuster/3.0.1 and status selection 200,204,301,302,307,401,403. Source historical scan completed in 21 seconds. Do not treat old release as install recommendation. Check command -v gobuster; gobuster version; gobuster dir --help. If missing and needed, sudo apt update then sudo apt install gobuster; review changes. Official https://github.com/OJ/gobuster ; https://github.com/OJ/gobuster/releases.
Local owned application only, example assumes local server and practice wordlist already exist:
```bash
gobuster dir -u http://127.0.0.1:5000/ -w ./practice-paths.txt -t 2
```
dir selects mode; -u base URL; -w list; -t threads. Each candidate generates request; compare status, redirect, body and size with baseline. Use moderate concurrency, agreed scope and stop on rate limit/errors. Generic 403 or soft 404 may not prove existence; 200 can be generic catch-all. Do not bypass forbidden resources.
| Path | Status | Meaning |
| --- | --- | --- |
| /.hta | 403 | Forbidden |
| /.htpasswd | 403 | Forbidden |
| /.htaccess | 403 | Forbidden |
| /index.php | 200 | Successful |
| /server-status | 403 | Forbidden |
| /wordpress | 301 | Permanent redirect |
Source WordPress setup screen found at /wordpress; unfinished setup may be risky, not proof of RCE. WordPress typical browser -> Apache/Nginx -> PHP CMS/themes/plugins -> MySQL/MariaDB. Restrict setup, update dependencies, protect admin. No scan or installation performed by assistant; current exercise starts with ordinary HTTP response, not broad scanning. For UniTrack/ProTrack-MX verify owned staging public paths and deny internal files.

[Standalone guide](Guides/Gobuster-Reference.md)

## 3. ffuf reference

ffuf (Fuzz Faster U Fool) Go-based web fuzzer. FUZZ placeholder replaced with candidate from list, request issued, response status/size/content reviewed. Compare Gobuster dedicated directory/DNS/vhost modes versus flexible HTTP placeholder and filters. Source mentions future Attacking Web Applications with Ffuf module, not an actual ffuf command. Local illustrative template http://localhost:5000/FUZZ with about/help/contact candidates. -w wordlist and -u URL, -t concurrency; version-specific flags documented in official help. No live fuzzing, credential guessing or parameter exploitation. Check command -v ffuf; ffuf -h; if needed use official releases https://github.com/ffuf/ffuf/releases or trusted distro package. Official https://github.com/ffuf/ffuf. If all responses appear same, compare a known nonexistent local route and response characteristics rather than assuming results. Respect rate limits and scope. For own projects use synthetic paths and avoid production load. No install required now.

[Standalone guide](Guides/FFUF-Reference.md)

## 4. SecLists reference

SecLists provides public lists for authorized testing: web content, DNS, usernames and other categories. Relevant source paths Discovery/Web-Content/common.txt and Discovery/DNS/namelist.txt. Git clone and apt are alternative methods, not both required:
```bash
git clone https://github.com/danielmiessler/SecLists.git
# Alternative if package exists:
sudo apt install seclists
```
Git clone downloads repository; apt package may be unavailable on standard Ubuntu. Directory names case-sensitive: source uses /usr/share/seclists/Discovery/Web-Content/common.txt and /usr/share/SecLists/Discovery/DNS/namelist.txt, not guaranteed actual locations. Check local path with ls or test -f before use. Clone only if needed, or use a small authored local list for owned practice. Official https://github.com/danielmiessler/SecLists ; https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/common.txt. Do not use password lists or bulk guessing in this exercise. No download/install performed.

[Standalone guide](Guides/SecLists-Reference.md)

## 5. DNS and virtual hosts

DNS maps domain names to records/addresses; virtual hosting selects site by HTTP Host and related TLS configuration. Multiple names may resolve to same server. Source fictional company inlanefreight.com historical discoveries: blog, customer, my, ns1, ns2, ns3. Possible blog, portals and name servers are guesses from names, not verified functions. Source Gobuster 3.0.1 dns -d domain -w wordlist, 10 threads, 1s timeout; newer releases use -do; inspect gobuster dns --help. Source suggests resolver 1.1.1.1 in /etc/resolv.conf; do not modify automatically generated WSL resolver unnecessarily, preserve working VPN; cat /etc/resolv.conf read-only. No DNS or vhost enumeration executed. Wildcard DNS and generic vhost responses can cause false positives. Verify names within explicit scope and avoid scanning third-party services. Official https://github.com/OJ/gobuster ; https://www.rfc-editor.org/rfc/rfc1034 ; https://www.rfc-editor.org/rfc/rfc9110. Project domain inventory and explicit hosting configs for own infrastructure.

[Standalone guide](Guides/DNS-and-Virtual-Host-Enumeration.md)

## 6. HTTP headers and cURL

cURL transfers data over protocols such as HTTP/S. -I HEAD headers, -L follow redirects, -i include headers/body, -v diagnostics, -o file, --max-time total timeout. HEAD may differ from GET; review Location and scope before following redirects. Source curl -IL historical fictional company response HTTP/1.1 200 OK, Date Fri 18 Dec 2020 22:24:05 GMT, Server Apache/2.4.29 (Ubuntu), Link WordPress REST API /index.php/wp-json/ rel api.w.org and shortlink, Content-Type text/html charset UTF-8. Header indicates reported technology, not authoritative version/weakness. 
| Status | Meaning | Interpretation |
| --- | --- | --- |
| 200 | OK | Request succeeded |
| 204 | No Content | Succeeded without body |
| 301 | Moved Permanently | Permanent redirect |
| 302 | Found | Temporary redirect |
| 307 | Temporary Redirect | Preserves request method |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | Server refuses request |
| 404 | Not Found | Missing or not disclosed |
| 429 | Too Many Requests | Rate limited |
| 500 | Internal Server Error | Unexpected server condition |
| Security header | Purpose |
| --- | --- |
| Content-Security-Policy | Restrict content sources |
| Strict-Transport-Security | HTTPS for host |
| X-Content-Type-Options | Prevent inappropriate MIME interpretation |
| Referrer-Policy | Control referrer information |
| Permissions-Policy | Control selected browser features |
| Set-Cookie | Secure, HttpOnly, SameSite protections where appropriate |
Missing headers are context-dependent, not automatic findings. Avoid exposing session cookies, tokens or headers in public notes. For current authorized HTB lab ordinary initial GET with headers `curl -i --max-time 20 "$TARGET"` where TARGET is exact assigned URL including port; do not auto-follow external redirects. Check installed curl --version. Windows PowerShell 5.1 curl may be alias; use curl.exe or WSL curl. Official https://curl.se/docs/manpage.html ; https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status ; https://cheatsheetseries.owasp.org/. No requests sent by assistant.

[Standalone guide](Guides/HTTP-Headers-and-cURL.md)

## 7. EyeWitness reference

EyeWitness captures screenshots and web metadata, helps categorize applications and record login pages; source mentions possible default credential identification, not evidence of authorized account access. Do not try guessed defaults. Browser is adequate for single assigned target; no install required. Official https://github.com/RedSiege/EyeWitness ; review upstream requirements and releases before future setup. Browser/headless environment and target reachability affect output. Verify screenshot timestamps, scope and redaction of personal information, cookies and secrets. No screenshots taken of actual target, no credential tests. For UniTrack/ProTrack-MX use synthetic staging screenshots in reports.

[Standalone guide](Guides/EyeWitness-Reference.md)

## 8. WhatWeb reference

WhatWeb web technology fingerprinting, clues from response headers, content and plugins. Historical single host output 200 OK, Apache 2.4.41, Ubuntu Linux HTTPServer, PHP 7.4.3 - phpinfo() title, RESERVED ZZ country, PHP license contact; these are observed strings not proof of geography/version or vulnerabilities. Historical subnet example also shows nginx 1.14.1 Red Hat test page, Apache file sharing service, PHP info page, OpenBSD httpd Fine Wines with Bootstrap, HTML5, jQuery 3.3.1, PHP 7.4.12, X-Powered-By, X-UA-Compatible and contact email. Source --no-errors suppresses errors; don't suppress diagnostic evidence initially. No subnet scan required; only own/single assigned scope. Check command -v whatweb and whatweb --version; apt install whatweb only if needed/available. Official https://github.com/urbanadventurer/WhatWeb . For projects compare fingerprint clues with dependency inventory, not CVE assumptions.

[Standalone guide](Guides/WhatWeb-Reference.md)

## 9. TLS certificate inspection

HTTPS protects transport via TLS. X.509 public cert fields: subject, issuer, organization where present, SAN (names), validity Not Before/After, public key, signature. Private key is not in certificate. Browser certificate view via connection/security information; do not bypass invalid certificate warnings. Source historic Megabank Limited subject/issuer organization, location and email metadata; course mentions possible social engineering relevance only in explicit scope. No phishing or targeting people. Certificate is not proof application secure. Names can inform approved asset inventory, not automatic scope expansion. Official https://www.rfc-editor.org/rfc/rfc5280 ; https://developer.mozilla.org/en-US/docs/Web/Security/Transport_Layer_Security. No TLS connection made. Own project: monitor expiry, validate hostname and trust chain.

[Standalone guide](Guides/TLS-Certificate-Inspection.md)

## 10. Robots.txt and client-side source

robots.txt instructs crawlers, not access controls. Source example:
```text
User-agent: *
Disallow: /private
Disallow: /uploaded_files
```
User-agent * matching crawlers; Disallow path guidance. Source historical /private leads to HTB admin login; HTML developer comment disclosed test credentials, not reproduced. No credential guessing or authentication attempted in current exercise. Browser Ctrl+U original HTML; F12 or Ctrl+Shift+I inspector live DOM; Ctrl+Shift+K Firefox console. JS can alter DOM. Browser receives HTML/CSS/JS/public assets; backend must retain private keys, database passwords, protected records and server-only logic. Original harmless comment:
```html
<!-- TODO: remove development placeholder before production -->
```
Do not store secrets in client code, comments or public assets; server-side authorization and secure secret management required. RFC 9309 https://www.rfc-editor.org/rfc/rfc9309.html ; Firefox docs https://firefox-source-docs.mozilla.org/devtools-user/. For UniTrack and ProTrack-MX ensure protected endpoints and RLS/authorization, no secret in frontend bundles. No actual target accessed by assistant.

[Standalone guide](Guides/Robots-and-Client-Side-Source.md)

## 11. Project application
UniTrack Flask production configuration/access control, private backups, secure headers and logs. ProTrack-MX React browser bundle is public; keep server-only Supabase secrets protected and use RLS/authorization. Both: supported tech inventory, valid TLS, robots not access control, authorized synthetic staging evidence. No actual vulnerabilities asserted or projects modified.

### Verified learner evidence — November 29, 2026

Learner used existing curl in Ubuntu WSL2. Initial GET with headers and 20-second timeout returned HTTP 200, Apache/2.4.41 (Ubuntu), HTML UTF-8, 990-byte homepage titled HTB Academy, with blog welcome heading and no obvious exposed credential. GET /robots.txt returned HTTP 200, text/plain, 45 bytes, User-agent: * and a disallowed administrative route (exact exercise route omitted). GET of the disclosed route returned HTTP 200, HTML 1666 bytes, PHP session cookie (value omitted), no-store/no-cache headers and POST login form with username/password inputs. HTML comment exposed test credentials (values omitted). Learner authenticated in Chrome using the course-provided laboratory credentials; screenshot showed Logout and an HTB flag. Exact flag, credentials, session identifier, temporary endpoint and screenshot excluded from public notes. No brute-force, additional installation, assistant-run HTTP requests or project modification. All required answer evidence verified; platform acceptance and XP not separately confirmed. Defensive remediation: remove exposed credentials from deployed content, rotate compromised secrets and invalidate affected sessions, enforce server-side authorization, and check build artifacts for secrets. Robots guidance is not authentication.

## Questions and Answers (always last)
Question 1 (+20): Try the web enumeration techniques on the assigned server and use the information to obtain the flag. First use existing Ubuntu WSL2 from PowerShell (wsl -d Ubuntu). No new tool required initially. Set TARGET to exact current assigned HTTP URL including port, then use curl -i --max-time 20 "$TARGET" to observe response. If redirect review actual Location before following; send response for step-by-step evidence review. Do not assume historic examples match actual target. Flag verified from learner screenshot; exact answer omitted; platform acceptance not separately confirmed. Do not publish exact flag, credentials or temporary endpoint. 

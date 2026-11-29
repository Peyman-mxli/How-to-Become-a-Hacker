# Gobuster reference

[Lesson](../08-Web-Enumeration.md)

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

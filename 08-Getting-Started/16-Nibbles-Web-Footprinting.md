# 16 — Nibbles: Web Footprinting

Independent notes based on HTB Academy Getting Started Section 16/23 supplied by the learner. One mandatory question (+20). The answer is explicitly provided in the lesson. No new scan, authentication attempt or lab connection was performed by the assistant.

![Web footprinting atlas](Assets/16-Nibbles-Web-Footprinting.svg)

[Offline evidence explorer](Assets/16-Nibbles-Web-Footprinting-Interactive.html) — download and open locally.

## 1. Web footprinting

Web footprinting collects information about an application, its technologies, exposed resources and access controls. It is iterative: identify the service, inspect ordinary HTTP responses, form hypotheses, evaluate evidence, and document conclusions. Only test owned or explicitly authorized systems.

The historical Nibbles example begins with a plain Hello world page and Apache 2.4.18 on Ubuntu. WhatWeb identifies the HTTP response and server but initially finds no CMS. Reviewing HTML source reveals a comment pointing to a blog directory. Comments are invisible in normal page rendering but visible in source and HTTP response bodies; they are not a security boundary.

## 2. Technology identification

The second historical WhatWeb response records a 301 redirect followed by 200 OK and identifies HTML5, jQuery, PHPSESSID, Nibbleblog generator metadata and the title Nibbles - Yum yum. These observations suggest a PHP-backed CMS. A cookie name or generator string is a clue, not proof of an exact implementation or version.

Local/owned demo command examples (optional; use an existing authorized local web service):

```bash
curl -i http://127.0.0.1:8000/
curl -s http://127.0.0.1:8000/
whatweb http://127.0.0.1:8000/
```

| Tool or option | Meaning |
|---|---|
| WhatWeb | Identifies web technologies from observable response features |
| curl -i | Includes HTTP response headers |
| curl -s | Suppresses progress and ordinary error messages |
| curl -L | Follows redirects |
| Browser View Page Source | Inspects returned HTML |
| Browser Developer Tools | Inspects rendered DOM, requests, responses and client-side behavior |

No tools need to be installed for this section. Official references: https://github.com/urbanadventurer/WhatWeb ; https://curl.se/docs/manpage.html

## 3. Directory enumeration and HTTP responses

The source introduces Gobuster directory mode and the SecLists common web-content wordlist. Wordlist-based discovery sends requests for candidate paths; response status, size, redirect behavior and content must be interpreted carefully. The source's historical run used ten threads, ten-second timeout, and status filters for 200, 204, 301, 302, 307, 401 and 403. These are example tool settings, not recommended defaults for production. Understand authorization, rate limits and service impact before any active test.

| Code | Meaning | Interpretation |
|---|---|---|
| 200 | OK | A response was returned; verify content |
| 204 | No Content | Successful response without body |
| 301 | Moved Permanently | Permanent redirect |
| 302 | Found | Temporary redirect |
| 307 | Temporary Redirect | Temporary redirect preserving method |
| 401 | Unauthorized | Authentication required or failed |
| 403 | Forbidden | Server refuses access |
| 404 | Not Found | Resource not found or intentionally concealed |

The supplied historical results showed administrative, content, theme, plugin, language, README and index resources. A root-level pass showed an index page and forbidden server-status resource. Directory listing exposed file names and folders. A status code alone does not establish a vulnerability; a 200 may even be a custom error page. Directory listing should be disabled where unnecessary, and sensitive resources must be protected by server-side authorization even if listing is disabled.

References: https://github.com/OJ/gobuster ; https://github.com/danielmiessler/SecLists ; https://developer.mozilla.org/en-US/docs/Web/HTTP/Status

## 4. Application version and vulnerability research

The course's README example reports Nibbleblog v4.0.3, codename Coffee, release 2014-04-01. It lists PHP 5.2 or higher, DOM, SimpleXML and GD modules and a writable content directory. These are historical application requirements, not modern deployment recommendations. A README may be stale; correlate metadata, package records and vendor information.

The lesson describes an authenticated file-upload weakness affecting Nibbleblog 4.0.3 and mentions a Metasploit module. Version identification establishes a candidate, not verified exploitability. Authentication and upload handling are separate security boundaries. Defenses include supported software, secure uploads, content validation, non-executable storage outside the webroot, least privilege and server-side authorization. This note does not reproduce payloads or operational exploitation sequences.

## 5. XML configuration and authentication

The historical example shows exposed XML files containing account metadata, failed-session and blacklist counters, as well as application settings such as name, slogan, URL path, locale, time zone, image sizes, theme, notifications and SEO values. The private-directory label did not enforce confidentiality. A username appearing in a file is an account-disclosure clue; it is not authorization to authenticate.

A harmless local formatting example:

```bash
printf '%s\n' '<config><name>Demo</name><theme>simple</theme></config>' | xmllint --format -
```

The pipe passes stdout to the next tool; --format indents XML; the final hyphen reads stdin. This is optional and assumes xmllint is already installed. Reference: https://gnome.pages.gitlab.gnome.org/libxml2/xmllint.html

The source describes failed login attempts, a password-reset email error and IP blacklist protection. It ultimately reports that application branding clues correlated with a weak password. Exact credentials and the step-by-step credential discovery or guessing sequence are not reproduced in this public educational note. The important defensive lesson is to use unique strong passwords, rate limiting, secure recovery, appropriate monitoring, protected configuration storage and MFA where supported. Lockout can limit repeated attempts but cannot compensate for weak credentials; never attempt to bypass a lockout.

The source mentions Hydra as an automated login-testing tool, Hashcat as an offline password-recovery tool, and CeWL as a custom wordlist generator. These are discussed conceptually; no commands, password lists or credential testing performed. Offline password security review requires explicit authorization and safe handling of credential material.

## 6. Evidence and remediation

| Historical observation | Security significance | Defensive response |
|---|---|---|
| HTML comment references a directory | Unintended information disclosure | Remove sensitive development comments |
| CMS and version information | Potential outdated component | Verify versions and update |
| Admin login reachable | Authentication surface | Enforce access controls and MFA where possible |
| Directory listings | Resource names exposed | Disable indexing and restrict access |
| Private XML publicly readable | Configuration/account metadata disclosure | Move private files outside webroot, enforce authorization |
| Weak password and failed attempts | Authentication risk | Strong unique secrets, rate limiting, alerts |

For UniTrack and ProTrack-MX, enforce backend authorization, keep private configuration outside publicly served paths, review static asset permissions, validate uploads and avoid secrets in comments or logs. No project changes made.

[Web technology fingerprinting](Guides/Web-Technology-Fingerprinting.md) · [HTTP resource exposure](Guides/HTTP-Resource-Exposure.md) · [XML and authentication security](Guides/XML-and-Authentication-Security.md)

## Questions and Answers

### Question 1 (+20 points)

Spawn the target VM and type "DONE" in the answer field to continue enumeration.

**Answer:**

```text
DONE
```

**Explanation:** This is a continuation checkpoint rather than a technical flag. The supplied lesson explicitly gives the answer and shows an assigned target. No external walkthrough is required. The learner must submit the answer in HTB; acceptance and reward are not independently verified.

No additional installation or purchase required. Original framed visuals and offline evidence explorer included; browser behavior not independently tested. Next Section 17.

# Proxy tools, DevTools and free resources

[Classroom](../README.md)

An intercepting proxy sits between a configured training browser and its approved destination, allowing inspection of HTTP exchanges. With HTTPS, interception involves the proxy's TLS trust setup; this can expose sensitive plaintext to the local proxy. Use a dedicated lab browser/profile only, verify the approved scope, avoid personal traffic and revert any temporary configuration as directed by the lab. Do not install a certificate globally merely for this lesson.

| Tool | Purpose | Limit |
|---|---|---|
| Burp Suite Community | Manual proxy/history and request analysis | Professional automated features are not required here |
| ZAP | Free open-source web assessment and proxy | Active scanning can affect services; no scanning here |
| Firefox DevTools | Inspect local browser behavior | Client-side behavior is only part of the system |
| Python | Local automated regression and data handling | Scripts need tests and explicit authorization for any network operation |

Optional preparation: read the official getting-started pages, identify request/response fields using the included static classroom, and compare expected policy. No proxy setup, CA installation, active scanning, request modification or account login is required. In a later assigned authorized lab, configure a dedicated browser and approved target following the exact exercise. [Burp official docs](https://portswigger.net/burp/documentation/desktop/getting-started); [ZAP getting started](https://www.zaproxy.org/getting-started/); [free Web Security Academy](https://portswigger.net/web-security).

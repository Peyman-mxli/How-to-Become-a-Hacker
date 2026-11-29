# 15 — Nibbles: Enumeration

Independent study notes based on the supplied HTB Getting Started Section 15/23. One required question (+20); published answer corroborated by three walkthroughs. No lab instance was spawned or scanned by the assistant.

![Enumeration methodology](Assets/15-Nibbles-Enumeration.svg)

[Offline scan-output companion](Assets/15-Nibbles-Enumeration-Interactive.html) — download and open locally.

## 1. Nibbles machine profile

| Property | Course information |
|---|---|
| Machine | Nibbles |
| Creator | mrb3n |
| Operating system | Linux |
| Difficulty | Easy |
| Release | January 13, 2018 |
| Points | 20 (historical machine listing) |
| User path | Web application |
| Privilege escalation theme | World-writable file / sudoers misconfiguration |

The source describes 201 retired standalone boxes at the time of writing; this is historical, not a current platform count. The walkthrough starts with known OS, machine identity and broad attack-path information: a grey-box learning exercise. Historical and temporary addresses are not needed for the notes. Only scan assigned training targets or owned systems.

## 2. Assessment approaches

| Approach | Prior knowledge | Advantages | Limitations |
|---|---|---|---|
| Black-box | Little or none | Simulates discovery from limited information | More reconnaissance; may miss hidden issues |
| Grey-box | Partial documentation, scope or low-level access | Focused coverage and realistic insider scenarios | Depends on accuracy of supplied information |
| White-box | Source, architecture and authorized privileged access | Deep coverage of logic and configuration | Less representative of an uninformed attacker |

The source notes that active HTB machines historically provided IP and OS only, approximating black-box testing. No single approach guarantees exhaustive coverage.

## 3. Nmap discovery and evidence

The course starts with a quick top-1,000-port TCP service/version scan, then compares full TCP coverage, independent banner observations and targeted script checks. Enumeration is iterative: observe, interpret, refine and document. A full TCP scan covers 1–65535; it does not automatically include UDP.

Commands below are from the lesson, with an assigned-lab placeholder rather than a live target. Replace the placeholder only in your own authorized lab.

```bash
nmap -v -oG -
nmap -sV --open -oA nibbles_initial_scan LAB_IP
nmap -p- --open -oA nibbles_full_tcp_scan LAB_IP
nmap -sC -p 22,80 -oA nibbles_script_scan LAB_IP
```

| Option | Meaning |
|---|---|
| -v | Verbose output |
| -oG - | Greppable output to stdout |
| -sV | Service/version detection |
| --open | Show open or potentially open results |
| -oA PREFIX | Write normal, XML and greppable outputs |
| -p- | All TCP ports 1–65535 in a TCP scan |
| -p 22,80 | Limit scan to selected ports |
| -sC | Default NSE script set |

The no-target command illustrates the default port list; it reports a warning and scans zero hosts. The default NSE scripts are not guaranteed harmless; understand script behavior and obtain permission. The lesson also discusses the named http-enum NSE script for common web resources; it yielded no useful additional findings in the historical example. A lack of findings does not establish security or complete coverage.

The three evidence formats are PREFIX.nmap (human-readable), PREFIX.xml (structured), and PREFIX.gnmap (legacy greppable). Save timestamps, scope, command parameters, output and interpretations in assessment notes. Preserve originals separately from sanitized reports.

## 4. Historical scan results

| Port | State | Service | Version / evidence |
|---|---|---|---|
| 22/tcp | open | SSH | OpenSSH 7.2p2 Ubuntu 4ubuntu2.8 |
| 80/tcp | open | HTTP | Apache httpd 2.4.18 (Ubuntu), corroborated by published sources |

The provided lesson redacts the Apache version, but the independent published walkthroughs below agree on 2.4.18. Initial example: 991 closed and 7 filtered ports, two open. Later script example: 998 closed ports. These are historical observations, not new scan results. Port state and counts can vary by scan conditions. CPE identifies a product/platform class; not proof of vulnerability or patch status.

Netcat banner observations in the lesson corroborate the SSH service; the HTTP connection opens but provides no spontaneous banner. SSH typically sends an identification string, whereas HTTP normally waits for a valid request. Source flags -n (numeric addressing) and -v (verbose) are Netcat options; syntax varies by implementation.

Default NSE script results include SSH host-key fingerprints (RSA, ECDSA, ED25519) and a web page without a title. Fingerprints identify keys; they are not passwords or private keys. The HTTP enumeration example reports a server header but no helpful additional directory findings. A banner alone is not proof of an exploitable vulnerability; verify patch and configuration evidence.

Illustrative reconstructed output (not a live scan):

```text
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.8
80/tcp open  http    Apache httpd 2.4.18 ((Ubuntu))
```

## 5. Applying the lesson

For owned UniTrack and ProTrack-MX development environments, maintain an approved service inventory, compare intended and observed listeners, record versions, review vendor patch status and avoid publishing live credentials or sensitive logs. No project changes were made.

[Assessment approaches](Guides/Penetration-Test-Assessment-Approaches.md) · [Nmap evidence](Guides/Nmap-Enumeration-and-Evidence.md)

Official documentation: https://nmap.org/book/man.html ; https://nmap.org/book/man-output.html ; https://nmap.org/book/nse.html ; https://nmap.org/book/man-version-detection.html

## Questions and Answers

### Question 1 (+20 points)

Run an Nmap script scan on the target. What is the Apache version running on the server? Answer format: X.X.XX.

**Answer:**

```text
2.4.18
```

**Explanation:** The supplied scan output identifies Apache on TCP port 80 but redacts its version. Three published walkthroughs corroborate the version: [Getting Started full solutions](https://3bdo-fathi.github.io/posts/htb-academy-part-1-getting-started/), [Sarah's Nibbles walkthrough](https://medium.com/@ssi51/htb-nibbles-4df183f79aac), and [0xdf Nibbles](https://0xdf.gitlab.io/2018/06/30/htb-nibbles.html). In an authorized lab, Nmap service-version output supplies the version; the course's script scan adds supporting service metadata.

Published answer cross-checked November 29, 2026. Current lab not spawned or scanned by assistant; HTB acceptance and +20 reward not independently verified. No installation or purchase required. Original visuals and offline comparison included; browser behavior not independently tested. Next Section 16.

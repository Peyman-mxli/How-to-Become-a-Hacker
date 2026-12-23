# Local reference — scope arithmetic and phase audit

[Classroom](README.md)

No active scan is required. Official Nmap syntax references: [host discovery](https://nmap.org/book/man-host-discovery.html) and [target specification](https://nmap.org/book/man-target-specification.html). Conceptually, active host discovery, port scanning and version detection send network probes; list-only enumeration is different and DNS lookup may otherwise occur. Use authorized scope only. The original demonstration range is not an assigned exercise target.

## Offline CIDR calculation with Python

```bash
python3 -c "import ipaddress; n=ipaddress.ip_network('192.0.2.0/24'); print(n.network_address,n.broadcast_address,n.num_addresses)"
```

`python3` selects the Python 3 interpreter, `-c` runs the quoted inline code, `ipaddress` is a standard-library module, `ip_network` parses the documentation-only CIDR prefix, and the three attributes report first/network address, last/broadcast address and number of address values. Expected output: `192.0.2.0 192.0.2.255 256`. No DNS or socket operations. This arithmetic alone does not identify available hosts. A /24 leaves eight variable bits. Windows can use `python -c ...` or `py -3 -c ...` if installed. No administrator privilege needed.

## Analyze a fictional phase-evidence plan

```bash
python3 Tools/analyze_phases.py Tools/mock-phases.csv
```

The first path is the script; second is an input CSV. Read-only, fixed schema. Expected 9 phases, 7 required, 5 evidence-ready, 2 pending, 2 excluded; evidence readiness 71.43%. This is not actual engagement completion, official XP or security coverage. All evidence references are dummy IDs.

```bash
sha256sum Tools/mock-phases.csv
```

Reads bytes and returns SHA-256 digest plus path; compare with a prior trusted digest to verify unchanged data, not truth or confidentiality. PowerShell equivalent: `Get-FileHash -Algorithm SHA256 -LiteralPath 'Tools/mock-phases.csv'`; algorithm selects digest and literal path avoids wildcard interpretation. Use only local fictional files. Troubleshoot missing interpreter/path using an installed environment or offline HTML; no paid service or installation.

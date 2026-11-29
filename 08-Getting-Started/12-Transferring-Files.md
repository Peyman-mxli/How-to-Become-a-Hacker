# 12 — Transferring Files

Independent notes based on learner-supplied HTB Getting Started Section 12/23. No mandatory questions or required lab. All examples use harmless files and authorized local or administrative environments.

![File transfer architecture atlas](Assets/12-Transferring-Files.svg)

[Offline file-transfer comparison and Base64 demonstration](Assets/12-Transferring-Files-Interactive.html) — download and open locally.

## 1. Overview

File transfers move bytes between source and destination. The source mentions Meterpreter Upload as a framework-specific file transfer capability; ordinary HTTP and authenticated SSH tools are independent alternatives. Distinguish transport, encoding, file type and integrity. Use only authorized data and destinations.

| Tool | Purpose |
|---|---|
| Python http.server | Simple development HTTP file server |
| wget | HTTP/HTTPS downloads |
| curl | Multi-protocol data transfer |
| scp | Secure copying over SSH |
| base64 | Binary-to-text representation |
| file | File format recognition |
| md5sum | Legacy checksum |
| sha256sum | Stronger integrity digest |

## 2. Using Python HTTP server and wget

The supplied lesson starts Python's HTTP server in a directory containing the desired file. It uses port 8000 and the wildcard IPv4 address 0.0.0.0 (all interfaces). Do not serve broad directories such as /tmp or home directories: directory listings and unrelated files may become accessible. Python's simple server is not intended for production or sensitive files.

Original optional local WSL2 demonstration, terminal 1:

```bash
mkdir -p ~/file-transfer-demo
cd ~/file-transfer-demo
echo "Learning file transfers" > lesson.txt
python3 -m http.server 8000 --bind 127.0.0.1
```

-m runs a module; http.server is the built-in server module; 8000 is the port; --bind limits the listener to loopback. In terminal 2:

```bash
wget http://127.0.0.1:8000/lesson.txt -O wget-copy.txt
```

-O sets output filename; without it wget usually derives the name from the URL. GET requests return file bytes. Stop the server with Ctrl+C in terminal 1 after practice. No actual execution required.

## 3. Using cURL

```bash
curl http://127.0.0.1:8000/lesson.txt -o curl-copy.txt
```

-o saves the body to the named file; -O (capital) instead derives a remote filename. wget supports recursive downloads while curl has extensive API and request configuration. HTTP itself is plaintext; HTTPS protects the connection when certificates are validated. Avoid disabling certificate checks. For an optional stricter download, curl --fail --show-error reports HTTP failures instead of silently treating an error page as a successful file. Check exit status and verify content.

The source wget transcript inconsistently reports 144.86K and 14,337 saved bytes; these historical values cannot both describe the same exact byte count. Do not infer integrity from progress indicators.

## 4. Using SCP

SCP copies files between systems over authenticated SSH. Example for an owned server with an authorized account (placeholder hostname, not a live lab endpoint):

```bash
scp lesson.txt alice@owned-server:/home/alice/lesson.txt
```

The first path is the source; user@host:path identifies the destination. The colon separates host and remote path. -P (capital) selects a non-default SSH port for scp; ssh uses lowercase -p. Current OpenSSH scp normally uses SFTP over SSH; older versions used SCP protocol. Authentication, host key verification and destination write permissions are necessary. Use approved accounts, verify server identity, and protect private keys. No connection performed.

## 5. Using Base64

Base64 converts bytes into ASCII characters using a 64-character alphabet; it is reversible encoding, not encryption, hashing or compression. Three bytes typically become four characters, with padding as needed. Encoded length excluding line breaks is 4 × ceil(bytes/3). GNU base64 -w 0 disables wrapping; -d decodes. The source uses a truncated binary illustration; that text cannot reconstruct the original file. An independent local example:

```bash
cd ~/file-transfer-demo
base64 -w 0 lesson.txt > lesson.b64
base64 -d lesson.b64 > decoded.txt
```

The > operator redirects output and overwrites an existing destination file. Base64 strings can be large and should not be used to bypass organizational data-transfer controls. Protect sensitive content even when encoded.

Example: the ASCII text Hello encodes to SGVsbG8= (no newline). One = is padding.

## 6. Validating file transfers

The source uses file to recognize an ELF 64-bit little-endian x86-64 executable, statically linked; format recognition is not proof of byte-for-byte equality or safety. ELF is Executable and Linkable Format, LSB is little-endian byte order. Source MD5 example 321de1d7e7c3735838890a72c9ae7d1d matches in the two illustrative outputs. MD5 is collision-broken and not appropriate for adversarial integrity/authenticity; use SHA-256 from a trusted source for security-sensitive checks.

Optional local verification (after both downloads and decoding, adjust paths to where each file was saved):

```bash
file lesson.txt decoded.txt
md5sum lesson.txt decoded.txt
sha256sum lesson.txt decoded.txt
cmp lesson.txt decoded.txt
```

Compare digest values, not filenames. cmp gives direct byte comparison and normally prints nothing on equality; exit status 0 means equal. Matching hashes are strong integrity evidence only if the expected hash is trusted; they do not certify that contents are safe or identify their author. For authenticity use verified signatures or an authenticated trusted channel.

## 7. Comparison and project applications

| Method | Requirements | Security properties |
|---|---|---|
| HTTP wget/curl | Reachable HTTP server | Plain HTTP not encrypted; HTTPS with verified TLS protects transport |
| SCP | Authorized SSH account and reachable service | Encrypted, authenticated transport with host key validation |
| Base64 | Encoder/decoder and approved text channel | Encoding only; roughly 33% size overhead |
| file + hashes | Local file and trusted reference | Format identification and integrity, not automatic safety |

UniTrack and ProTrack-MX: use authenticated upload/download endpoints, authorization checks, size limits, content validation, TLS, generated filenames and storage outside executable directories; verify backups with strong digests and protect secrets. No project changes made.

[HTTP transfer guide](Guides/HTTP-File-Transfer.md) · [SCP guide](Guides/SCP-Secure-File-Copy.md) · [Base64 guide](Guides/Base64-File-Encoding.md) · [File integrity guide](Guides/File-Transfer-Integrity.md)

References: https://docs.python.org/3/library/http.server.html ; https://www.gnu.org/software/wget/manual/wget.html ; https://curl.se/docs/manpage.html ; https://man.openbsd.org/scp ; https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html ; https://www.rfc-editor.org/rfc/rfc4648 ; https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html ; https://academy.hackthebox.com/module/details/24

## Questions and Answers

No mandatory questions, flags or required lab appear in the supplied Section 12. Optional examples are independent local demonstrations, not required exercises. No commands, installations, network connections or actual file transfers performed by assistant. Study documented; platform completion unverified. Original diagrams and offline interactive model were created; browser rendering and interaction were not independently tested.

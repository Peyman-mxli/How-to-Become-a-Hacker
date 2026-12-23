# Payload pattern matching and TCP reconstruction

[Class index](README.md)

## NGrep

NGrep uses extended regex patterns on packet data and accepts libpcap filtering. It is helpful for troubleshooting non-encrypted protocols; packet boundaries may split a pattern, and TLS ciphertext is not readable HTTP. FTP and HTTP plaintext may contain credentials, so restrict analysis to authorized synthetic data.

Optional Ubuntu install: after checking `command -v ngrep`, use `apt-cache policy ngrep`, and only if needed `sudo apt install ngrep`. `ngrep -V` shows version; inspect `ngrep -h` for local syntax. From the classroom directory with generated PCAP:

```bash
ngrep -I nta-demo.pcap -q 'GET' 'tcp and port 80'
```

`-I` selects an input capture, `-q` quiets ancillary progress output, `GET` is a regex matching the synthetic request, final expression selects TCP port 80. Expected: a packet from 192.0.2.10 to 192.0.2.20 containing GET /health. No credentials. In production, matches can be partial and false positives; correlate with decoded traffic and endpoint logs.

## tcpick

Legacy libpcap tool tracks TCP connections and can display/reconstruct captured streams. Ubuntu Noble lists it in universe; it is optional and older, so prefer Wireshark/TShark for maintained analysis workflows. Check `apt-cache policy tcpick`, then `sudo apt install tcpick` only if available/needed. `tcpick -h` is local help.

```bash
tcpick -r nta-demo.pcap
```

`-r` reads a capture rather than opening an interface; output may report connection states, including the incomplete fictional attempts. Do not export arbitrary payloads. For richer stream examination open the same fixture in Wireshark and use Follow TCP Stream. Gaps in capture, sequence handling and incomplete streams affect results; tool output is not proof of data transfer or successful application access.

Optional validation: compare packet-level NGrep match and connection-level tcpick or Wireshark output. If no match appears, verify filename, port and plaintext; if legacy tool unavailable, skip it. Cleanup generated synthetic PCAP after use if desired; no need to remove packages shared by other work.

References: [ngrep manual](https://github.com/jpr5/ngrep/blob/master/ngrep.8), [tcpick package](https://packages.ubuntu.com/noble/tcpick), [tcpick manual](https://manpages.ubuntu.com/manpages/stonking/man8/tcpick.8.html) (different Ubuntu release; consult the installed manual).

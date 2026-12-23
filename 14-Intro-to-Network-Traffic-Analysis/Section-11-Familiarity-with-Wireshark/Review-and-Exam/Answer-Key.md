# Explained model answers

[Exam](Exam.md) | [Classroom](../README.md)

Award 5 marks each: 3 for core result, 2 for valid reasoning/limits. Accept equivalent technically correct examples.

## 1. A Windows browser runs while you capture in WSL eth0. Why may no relevant traffic appear?

Windows routing and guest virtual/NAT topology differ. Identify actual browser egress adapter and capture at authorized point, considering VPN.

## 2. Why check Wireshark version and install path before installing?

Avoid unnecessary installation/system changes, confirm actual supported app and capabilities. Default path absence does not prove app absent.

## 3. You need only traffic involving one authorized IPv4 address. Write the general capture expression.

host ADDRESS (or ip and host ADDRESS for IPv4 explicitly); substitute actual assigned local address. It matches both directions, not just browser process.

## 4. What additional consideration applies to dual-stack IPv4/IPv6 browsing?

IPv4-specific host filter misses IPv6. Identify actual authorized IPv6 address and include it only if within scope; temporary addresses may change.

## 5. Why start a bounded capture before visiting the test pages?

Capture initial DNS/connection events, limit privacy/storage exposure, stop and save as new file. A late capture may miss beginnings.

## 6. Explain how to distinguish TCP attempts from successful ordinary connections.

Group by bidirectional tuple/stream, verify SYN, SYN-ACK and matching final ACK; RST/failed attempts/retries not counted as establishments.

## 7. Does a browser with many TCP connections prove malware?

No. CDNs, parallel requests, assets, redirects and background processes can be normal. Correlate behavior, timing and approved endpoint logs.

## 8. Why may the packet list show TLS or QUIC but not GET and POST?

HTTPS encrypts HTTP; QUIC/H3 integrates protected transport. Without approved keys, status/path/headers usually not visible, and application protocol decode depends on context.

## 9. Explain why a browser may show no conventional DNS or cleartext HTTP during a visit.

Caching/reuse, DoH/DoT, HTTPS upgrades, redirects, HSTS, VPN or capture scope may prevent visible DNS/plaintext. State observed evidence, not assumed.

## 10. If DNS query at 0 ms and reply at 900 ms while other measured stages are under 100 ms, what do you conclude?

DNS is largest observed interval in this sample, worth investigating, not proof of root cause. Compare resolver path, cache, repeated tests and endpoint logs.

## 11. What is a useful private capture evidence record?

Scope, source/path, tool/version, interface/address, filter, date/timezone, counts, SHA-256, frame/stream/time observations, limitations, and next validation step.

## 12. How should unknown sample captures containing suspicious content be handled?

Keep decoder updated, use isolated authorized offline analysis, avoid executing/extracting/replaying malicious payloads or sharing confidential captures; choose benign samples for beginners.

Below 48/60: read the relevant chapter again before retaking.

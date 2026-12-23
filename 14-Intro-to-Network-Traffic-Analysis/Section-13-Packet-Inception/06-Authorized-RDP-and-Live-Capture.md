# Connect to the designated lab capture host

[Classroom](README.md) | [Reference](Command-Reference.md)

Use the Academy VPN from your own WSL2 Linux/VM environment or the course Pwnbox. The learner previously had FreeRDP 3 in WSL2; check current availability with `command -v xfreerdp3` (older binary may be `xfreerdp`). First complete the offline task before spending a session. Spawn only the designated course target, verify its current IP and permission, then check route and client availability. Use the current course credentials privately; never store credentials or temporary target IP in GitHub. The connection syntax is `xfreerdp3 /v:<assigned-target> /u:<lab-user>` (substitute actual values, never literal angle brackets; prompt for secret if the client supports it). Check `xfreerdp3 /help` for the installed build. Avoid command-line passwords and disabling certificate verification. Verify server identity through the lab-provided fingerprint or authorized guidance; if mismatched, stop and investigate.

Once connected, open Wireshark on the remote lab desktop. The designated interface is ens224 (case/name as actually listed), different from local VPN tun0, WSL eth0 or the RDP transport. Capturing only local RDP traffic does not give the remote network segment's plaintext HTTP/FTP. Choose Capture > Options and identify correct interface by name/address/activity. Stop after a bounded few minutes as instructed and save locally in the authorized lab. Do not change permissions, interfaces, firewall or system settings without need and authorization.

If no relevant frames appear, check the remote interface, duration, current target and lab generator availability; don't broaden collection to unrelated networks. Record UTC capture interval, interface, total frames, drop counters when available, file hash and actual relevant results.

## References

- [Wireshark capture options](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html)
- [Wireshark display filter manual](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [HTTP display fields](https://www.wireshark.org/docs/dfref/h/http.html)
- [Follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Export objects](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html)
- [FTP protocol and dynamic ports](https://wiki.wireshark.org/FTP)
- [JFIF format specification](https://www.w3.org/Graphics/JPEG/jfif.pdf)
- [PNG specification](https://www.w3.org/TR/png-3/)
- [HTTP semantics RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)
- [NIST incident response recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

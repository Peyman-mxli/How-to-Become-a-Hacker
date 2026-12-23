# Correlate packet observations with endpoint audit evidence

[Classroom](README.md) | [Command reference](Command-Reference.md)

Network observation can show data transfer, requests and replies; host audit records can corroborate security effects when configured and available. Windows Security Event 4720 records user-account creation, 4732 records member addition to a security-enabled local group, and 4624 records a successful logon (type 10 is RemoteInteractive). Audit policy, log retention, host timezone and clock skew affect availability. The absence of an event is not proof an action did not happen. Event 4732 does not identify privilege by itself; verify the actual group and scope.

Correlate target hostname, account SID or unique account identifier, subject identity, source address if available, logon/session identifier, process context, event time and packet time. Use UTC and document time conversion/clock offset. In a fictional 10:00:01 observed TCP exchange and 10:00:04 account event, time proximity alone is insufficient to establish cause; check shared identifiers and authorized maintenance records. Treat source IP as an observed endpoint, not a human identity.

Optional read-only PowerShell on a deliberately authorized Windows investigation host: query a restricted fixed time window for relevant audit IDs (see command reference). Security log reader privileges may be required. Do not change audit policy or execute commands from a recovered stream. Export only approved minimal metadata. The accompanying fictional CSV has separate synthetic audit rows expressly not proof of a causal relationship.

## Authoritative references

- [NIST SP 800-61 Rev. 3: Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [HTB network traffic analysis overview](https://www.hackthebox.com/blog/network-traffic-analysis)
- [Wireshark capture properties](https://www.wireshark.org/docs/wsug_html_chunked/ChStatSummary.html)
- [Wireshark conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Wireshark display filter reference](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Wireshark follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Wireshark Expert Information](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvExpert.html)
- [Microsoft event 4720: account created](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4720)
- [Microsoft event 4732: security-enabled local group membership](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4732)
- [Microsoft event 4624: successful logon](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4624)
- [MITRE ATT&CK T1136: Create Account](https://attack.mitre.org/techniques/T1136/)
- [MITRE ATT&CK T1021.001: Remote Desktop Protocol](https://attack.mitre.org/techniques/T1021/001/)
- [FreeRDP command-line guidance](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)

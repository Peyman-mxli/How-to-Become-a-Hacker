# Task 1 — validate installation and learn GUI menus

[Classroom index](README.md)

For the learner's Windows 11 desktop, prefer native Wireshark installed from [official website](https://www.wireshark.org/download.html). Verify existing install before reinstalling. In PowerShell:
```powershell
Test-Path "$env:ProgramFiles\Wireshark\Wireshark.exe"
```
True means the conventional file path exists; False may mean a custom installation, not definitive absence. Launch via Start search, verify Help > About Wireshark and record version. If missing, pause for approved installation from official source with Npcap for captures; consult Section 10 for checksum/signature verification. Do not install paid tools or run the entire GUI elevated. On Ubuntu GUI use `command -v wireshark`; TShark is an alternatives for headless analysis but does not replace the required GUI familiarization.

| Menu | Role |
|---|---|
| File | open, save as, export |
| Edit | find/preferences as applicable |
| View | columns, time format, pane visibility |
| Go | navigate records |
| Capture | Options, Start/Stop, Restart, Capture Filters, Refresh Interfaces |
| Analyze | display filters, Follow streams, Expert Information |
| Statistics | protocol hierarchy, conversations, endpoints, I/O graphs |
| Help | documentation, About/version |

Menu placement/labels may vary by version/platform. Capture Options defines selected interfaces and BPF filter before starting. Start/Stop can share Ctrl+E, Restart can discard/change context, refresh repopulates interfaces. Verify state before restarting, save the original when needed. The toolbar offers equivalent actions; distinguish active capture state from offline opening. Revisit packet list, details and bytes, display filter bar, and status bar from Section 10. Evidence required: actual version and observed GUI/menu access. No learner execution yet.

## References

- [Wireshark user guide: Capture menu](https://www.wireshark.org/docs/wsug_html_chunked/ChUseCaptureMenuSection.html)
- [Capture options and interface selection](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html)
- [Capture filter syntax](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html)
- [Display filter syntax](https://www.wireshark.org/docs/man-pages/wireshark-filter.html)
- [Follow protocol streams](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
- [Conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Microsoft Get-NetIPConfiguration](https://learn.microsoft.com/powershell/module/nettcpip/get-netipconfiguration)
- [Microsoft WSL networking](https://learn.microsoft.com/windows/wsl/networking)
- [RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293.html), [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), [RFC 9114 HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)

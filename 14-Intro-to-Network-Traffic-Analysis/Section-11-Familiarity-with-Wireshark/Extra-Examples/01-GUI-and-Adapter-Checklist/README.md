# GUI menu and interface checklist

[Examples index](../README.md)

Use native Windows Wireshark for Windows browsing. Open Help > About, inspect Capture > Options, Capture Filters and Refresh Interfaces. Do not start until scope is confirmed. In PowerShell:
```powershell
Get-NetIPConfiguration
Get-NetAdapter | Format-Table Name,Status,InterfaceDescription
```
Compare adapter names and addresses with Wireshark welcome screen. Example host 192.0.2.10 is documentation only, not your local IP. Actual observations differ. Do not configure VPN or drivers without authorization. Clear old filters and close without capturing if optional review only.

# Connectivity, instance reset and evidence

[Lesson 15](../15-AD-Administration-Guided-Lab-Part-II.md)

| Observed issue | Interpretation / response |
|---|---|
| AD Web Services default-drive warning before join | Workgroup context; explicit discovery and credentials |
| Invalid DNS name character | Trailing bracket typo; not proof of DNS outage |
| RDP connection refused after restart | TCP listener unavailable at that moment; reconnect once available |
| Local session AD credentials rejected | Supply authorized domain credential and explicit DC |
| RDP transport timeout | Connection interrupted |
| PowerShell pasted into Bash | Wrong shell; Ctrl+C and reconnect |
| No route to host | Network/target reachability failure before authentication |
| Target spawning then new addresses | Verify current assignment and baseline |
| Replacement WORKGROUP state | Previous join not retained by replacement workstation |
| Missing department OU | Verify parent; create only required OU |
| Windows feed offline | Unrelated UI warning; dismiss and verify trust |

Recommended diagnostics (not independently executed in the exercise): ip -br addr show tun0; ip route get CURRENT_HOST; nc -zv -w 5 CURRENT_HOST 3389. Do not interpret a suggested diagnostic as actual output. No route and connection refused are different failure modes, neither proves a password error.

Record successful observations separately from expectations and suggested remediation. Do not blindly rerun changes after a reset. Compare the new environment, use current target addresses and verify current state. Never assume an identical IP means identical instance. Keep secrets and private target endpoints out of public documentation.

The final secure channel returned True and the OU placement was verified. The recreated OU had no direct GPO links. Effective inherited policies, Part I GPO existence elsewhere and endpoint enforcement were not tested.

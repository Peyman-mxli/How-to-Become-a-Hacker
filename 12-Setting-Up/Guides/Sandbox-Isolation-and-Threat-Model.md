# Sandbox isolation and threat model

Identify assets, trust boundaries, permitted resources and residual risk. Firejail restricts local processes through kernel controls and profiles. Kasm streams server-side workspaces over HTTPS. Neither is a substitute for identity, patching or safe user behavior. Shared kernel, display sockets, clipboard, network egress and mounted data are relevant boundaries.

## Decision matrix
| Scenario | Approach | Limitation |
|---|---|---|
| Offline text editor | Restricted local sandbox | Verify profile and file access |
| Remote browser | Kasm with controlled policy | Remote logs and phishing remain |
| Hostile code | Dedicated hardened VM/lab | VM escape and network risks remain |
| Sensitive documents | Trusted approved environment | Avoid unnecessary transfers |

Use benign synthetic exercises, not actual suspicious links. Review permissions and record observed evidence separately from expected outcomes.
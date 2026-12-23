# SMB architecture, ports and session semantics

[Class index](README.md)

SMB (Server Message Block) enables remote access to file shares, printers and named pipes. Modern SMB 2/3 direct transport conventionally uses TCP 445; legacy SMB over NetBIOS session uses TCP 139. NetBIOS name resolution is UDP/TCP 137, datagram service UDP 138; distinguish these supporting services from reliable session traffic. Supported Windows editions can use SMB over QUIC with TLS 1.3 on UDP 443 (configuration/edition requirements); QUIC is a reliable transport using UDP, not plain UDP file transfer.

| Stage | Expected evidence (when visible) |
|---|---|
| TCP setup | SYN, SYN-ACK, ACK |
| Negotiate | Dialect and capabilities |
| Session Setup | Authentication exchange and status |
| Tree Connect | Request access to a named share |
| Create/Open | Open path/handle, subject to permissions |
| Read/Write, Close | Operations and results |
| Logoff/disconnect | Session close |

Server authentication/access control can involve Kerberos or NTLM, and configured guest access varies. Signing verifies SMB message integrity/authentication; encryption protects data from observation (not all dialects/support configurations have it). Do not assume all SMB is plaintext or every port-445 flow is file access. Server permissions and share permissions both matter. Use network segmentation, approved authentication policies, least privilege, maintained SMB dialects and logging; no production configuration changes are required.

Read-only Windows inventory examples: `Get-SmbConnection` lists connections from local SMB client, `Get-SmbMapping` lists mappings, `Get-SmbShare` lists shares on local system where permitted. No remote host, mounting, access attempts or configuration changes. Do not publish real share names or identities. Linux Samba utilities are optional; no install needed. Do not probe an unauthorised file server.

References: [direct SMB hosting](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/direct-hosting-of-smb-over-tcpip), [SMB over QUIC](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-over-quic), [SMB features](https://learn.microsoft.com/windows-server/storage/file-server/smb-feature-descriptions).

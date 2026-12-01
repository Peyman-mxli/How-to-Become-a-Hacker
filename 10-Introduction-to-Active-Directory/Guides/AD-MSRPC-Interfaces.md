# AD MSRPC interfaces

[Lesson](../07-Kerberos-DNS-LDAP-MSRPC.md)

## MSRPC

Microsoft Remote Procedure Call implements client-server interprocess calls; RPC interfaces expose defined operations with authorization checks. TCP 135 is Endpoint Mapper, not all RPC traffic; modern Windows commonly uses dynamic TCP 49152–65535 (configurable). Some RPC interfaces use SMB named pipes on TCP 445. Firewall rules must match role, transport and approved paths.

| Interface | Legitimate purpose | Defensive concern |
|---|---|---|
| lsarpc (LSA) | Security policy and identity-related operations | Restrict sensitive policy access, audit changes |
| netlogon | Domain secure-channel and authentication-related operations | Protect secure channels and DCs, patch |
| samr | Remote account/group management and permitted queries | Review remote SAM policy and authorized callers |
| drsuapi | Directory Replication Service operations between DCs | Restrict replication rights and monitor anomalous replication |

The source mentions BloodHound and SAMR reconnaissance: a relationship graph can help authorized audit, not prove compromise. Remote SAM defaults vary by role/version/policy; test application dependencies before restricting. Microsoft's policy name is Network access: Restrict clients allowed to make remote calls to SAM. The course describes replication as copying NTDS.dit: technically DRS replicates directory objects/attributes, not a raw database file transfer. Abuse of sensitive replication privileges can expose credential material; no replication abuse or credential extraction steps included. Protect DC administration, access control, authentication paths, logs and backups.

[Microsoft RPC ports](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/restrict-ad-rpc-traffic-to-specific-port) · [DRS overview](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-drsr/eac7ee18-3630-449d-aefe-d7108d85b4cc)

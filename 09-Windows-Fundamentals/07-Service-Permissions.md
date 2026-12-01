# 07 — Service Permissions

Module 09 | Section 7/15 | December 1, 2026 | No mandatory questions in supplied lesson.

[Module index](README.md) · [Service security guide](Guides/Windows-Service-Security.md) · [SDDL guide](Guides/Service-SDDL.md) · [Command reference](Tools/09-Service-Permission-Auditing.md) · [Offline explorer](Assets/07-Service-Permissions-Interactive.html)

## Mandatory homework

No questions are present; the supplied section ends with Mark Complete & Next. No state changes, connections or installations required.

## Why service permissions matter

Services can operate continuously under identities with access to local and network resources. Separate four boundaries: service execution identity, SCM service-object access control, executable and directory NTFS permissions, and Registry configuration ACL. Weak third-party installation permissions or administrator mistakes can undermine integrity, availability and privilege isolation. The lesson discusses risks involving unapproved DLLs, binaries, persistence and elevated execution. Inspect and document these risks without replacing binaries, changing real service configuration or executing payloads.

![Original framed security diagrams](Assets/07-Service-Permissions.svg)

## Dedicated service identities and DHCP example

The supplied example has an employee named Bob whose personal account is used for DHCP. Disabling Bob's account at departure can prevent later service logons/restarts, interrupting address assignment and renewal. DHCP (Dynamic Host Configuration Protocol) leases IP addresses and supplies network settings. Existing leases do not immediately disappear. Service installers do not universally default to the current administrator account; the actual configuration depends on the product. Use a supported dedicated identity with the minimum necessary permissions rather than personal employee credentials. Account rotation, availability and ownership must be documented.

| Built-in service identity | Local access | Network identity |
|---|---|---|
| LocalSystem | Extensive local privileges | Computer account |
| LocalService | Limited local privileges | Anonymous credentials |
| NetworkService | Limited local privileges | Computer account |

Other supported service identities include virtual accounts, dedicated accounts and managed service accounts (gMSAs in eligible domain deployments). Least privilege is a per-service design decision, not a rule that all services should run under the same account. Review vendor requirements. Sources: Microsoft service user accounts and managed service account documentation.

## Services.msc

Run services.msc using Win+R. Locate Windows Update (wuauserv), open Properties. General displays internal service name, display label, description, configured binary path, startup type and status. Log On displays the execution identity. Recovery describes configured responses to first, second and subsequent failures, such as restart or a program action. Dependencies show required components and dependents. Recovery programs and binary paths are security-sensitive configuration; inspect expected values, identities and ACLs. No recovery actions or service paths changed. The source screenshots are described rather than copied.

## Read-only service configuration inspection

~~~cmd
sc.exe qc wuauserv
sc.exe query wuauserv
sc.exe qfailure wuauserv
~~~

Use sc.exe explicitly in PowerShell to avoid the sc alias in Windows PowerShell. qc queries configuration; query checks state; qfailure reads recovery configuration. Source example (historical, not live):

~~~text
SERVICE_NAME: wuauserv
TYPE               : 20  WIN32_SHARE_PROCESS
START_TYPE         : 3   DEMAND_START
ERROR_CONTROL      : 1   NORMAL
BINARY_PATH_NAME   : C:\WINDOWS\system32\svchost.exe -k netsvcs -p
LOAD_ORDER_GROUP   :
TAG                : 0
DISPLAY_NAME       : Windows Update
DEPENDENCIES       : rpcss
SERVICE_START_NAME : LocalSystem
~~~

TYPE 20 is the hexadecimal-style SC display of shared-process Win32 service (0x20). START_TYPE 3 indicates demand start; ERROR_CONTROL 1 normal startup error handling; BINARY_PATH_NAME is the executable command line with service-host grouping arguments; LOAD_ORDER_GROUP and TAG can affect applicable startup ordering; DISPLAY_NAME is a human-friendly name; DEPENDENCIES identifies prerequisites; SERVICE_START_NAME is the configured identity. Current Windows configuration may differ.

Remote read-only syntax, for an explicitly authorized machine (placeholder):
~~~cmd
sc.exe \\LAB_HOST query wuauserv
~~~
SCM network access, permissions, identity and connectivity determine success. The supplied source demonstrates an attempted stop returning OpenService FAILED 5 / Access is denied, then an elevated modification of the Windows Update binary path to an unrelated program. This is a demonstration of why configuration rights matter, not a recommended procedure. Error 5 means access denied; elevation alone is not a guarantee of permission. Do not stop or repoint Windows Update. Compare configuration to an approved baseline and report unauthorized deviations.

## Security descriptors and SDDL

A securable object has a security descriptor describing owner, primary group, DACL and optional SACL. The owner and group are separate fields, not a group containing the ACLs. DACL controls access; SACL can specify auditing and other security information such as mandatory labels. Audit generation depends on policy. SDDL = Security Descriptor Definition Language, a textual encoding of the descriptor.

~~~cmd
sc.exe sdshow wuauserv
~~~

Supplied historical descriptor:
~~~text
D:(A;;CCLCSWRPLORC;;;AU)(A;;CCDCLCSWRPWPDTLOCRSDRCWDWO;;;BA)(A;;CCDCLCSWRPWPDTLOCRSDRCWDWO;;;SY)S:(AU;FA;CCDCLCSWRPWPDTLOSDRCWDWO;;;WD)
~~~

D: DACL; S: SACL; O: owner; G: primary group. An ordinary ACE has six semicolon-separated fields: (type;flags;rights;object_guid;inherit_object_guid;trustee). In (A;;CCLCSWRPLORC;;;AU), A means allow, empty flags and GUID fields, rights are CC LC SW RP LO RC, AU is Authenticated Users. A/D allow/deny; AU in the first field is audit ACE type, AU in final field is Authenticated Users. BA Built-in Administrators; SY LocalSystem; WD Everyone; FA in audit flags means failed access auditing. SID aliases and literal SID strings can both appear in SDDL.

| Code | Service right | Interpretation |
|---|---|---|
| CC | SERVICE_QUERY_CONFIG | Read configuration |
| DC | SERVICE_CHANGE_CONFIG | Modify configuration |
| LC | SERVICE_QUERY_STATUS | Query service state |
| SW | SERVICE_ENUMERATE_DEPENDENTS | List dependent services |
| RP | SERVICE_START | Start service |
| WP | SERVICE_STOP | Stop service |
| DT | SERVICE_PAUSE_CONTINUE | Pause/resume |
| LO | SERVICE_INTERROGATE | Request updated status |
| CR | SERVICE_USER_DEFINED_CONTROL | Send service-defined controls |
| SD | DELETE | Delete service object |
| RC | READ_CONTROL | Read security descriptor information |
| WD | WRITE_DAC | Change DACL |
| WO | WRITE_OWNER | Change ownership subject to rules |

These two-letter rights encode bits whose meaning depends on object type; do not interpret registry/file/service masks identically. In the example Authenticated Users can query config/state/dependents, start, interrogate and read security information. The BA and SY entries list all 13 rights above. The SACL entry is an audit rule for failed access, not a DACL grant. Evaluate complete descriptors, token group membership, privileges and requested operations; do not infer effective access from one ACE. A read-only permission inventory is not proof of exploitability. Flag unauthorized sensitive rights for review rather than attempting to use them.

## Registry ACLs via PowerShell

~~~powershell
Get-Acl -Path HKLM:\System\CurrentControlSet\Services\wuauserv | Format-List
~~~

This is the service's Registry key ACL, NOT the SCM service object's security descriptor. sc.exe sdshow returns the latter. NTFS ACL is a third distinct object. Source registry output shows owner/group SYSTEM; Users ReadKey, Administrators FullControl, SYSTEM FullControl, Creator Owner inheritable entries, application packages ReadKey and a capability SID. Numeric values -2147483648 and 268435456 correspond to generic read (0x80000000, represented signed) and generic all (0x10000000), not negative permission or a count. The registry SDDL starts O:SYG:SYD:AI; AI auto-inherited, ID inherited ACE, CI container inherit, IO inherit only, KR key read, KA key all access, GR generic read, GA generic all. BU built-in Users, CO Creator Owner, AC All Application Packages. Exact capability SID from historical example is not needed for the audit. The empty Audit field does not establish that no audit policy exists. sc may show trustee aliases or literal SIDs; the lesson's statement that it cannot show SIDs is too broad.

~~~powershell
$acl = Get-Acl -LiteralPath 'HKLM:\System\CurrentControlSet\Services\wuauserv'
$acl | Select-Object Owner,Group,Sddl
$acl.Access | Select-Object IdentityReference,RegistryRights,AccessControlType,IsInherited,InheritanceFlags,PropagationFlags
Get-CimInstance Win32_Service -Filter "Name='wuauserv'" | Select-Object Name,State,StartName,PathName
~~~

Use the actual inspected binary and its parent path for a separate file ACL review, without changing permissions. Example for the supplied historical binary:
~~~cmd
icacls "C:\Windows\System32\svchost.exe"
icacls "C:\Windows\System32"
~~~
Do not assume the historical path is the actual configured path. Read-only inspection can fail due to ACLs; record that limitation. Use narrow, authorized queries; no elevation or service changes executed.

## Defensive application and evidence

For a hypothetical Windows deployment of UniTrack or ProTrack-MX, inventory approved service identities, binary locations, recovery actions and ACLs. Protect app executables, dependencies and secrets; avoid personal accounts and unnecessary SYSTEM rights. Investigate configuration changes with approved baselines, service logs and change records. A suspicious path is not proof of compromise. Maintain availability and separate service, Registry and filesystem access. No live assessment or project changes.

## Official references

- [Service security and access rights](https://learn.microsoft.com/en-us/windows/win32/services/service-security-and-access-rights)
- [Service user accounts](https://learn.microsoft.com/en-us/windows/win32/services/service-user-accounts) · [Managed service accounts](https://learn.microsoft.com/windows-server/identity/ad-ds/manage/understand-service-accounts)
- [SC utility](https://learn.microsoft.com/en-us/windows/win32/services/configuring-a-service-using-sc) · [sc sdshow](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc742133(v=ws.11))
- [SDDL](https://learn.microsoft.com/en-us/windows/win32/secauthz/security-descriptor-definition-language) · [ACE strings](https://learn.microsoft.com/en-us/windows/win32/secauthz/ace-strings) · [SID strings](https://learn.microsoft.com/en-us/windows/win32/secauthz/sid-strings)
- [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl)
- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)

## Questions and Answers

No mandatory or optional questions were supplied in Section 7. No answer submission is required. Documentation completed; platform Mark Complete & Next is a separate learner action. No live commands, installs, credential collection, service modifications or XP claims. Next: Section 8.

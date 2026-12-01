# 14 — Windows Security

Module 09 | Section 14/15 | December 1, 2026 | Two mandatory +20 questions; acceptance pending.

[Module index](README.md) · [Identity and access](Guides/Windows-Identity-and-Access.md) · [Endpoint controls](Guides/Windows-Endpoint-Security.md) · [Audit commands](Tools/18-Windows-Security-Auditing.md) · [Offline explorer](Assets/14-Windows-Security-Interactive.html)

## Mandatory answers first

1. S-1-5-21-2614195641-1726409526-3792725429-1003
2. NordVPN

Three public walkthroughs explicitly corroborate both values (references at end). The source's sample Bob SID is not the assigned bob.smith SID. Actual machine-specific account identity and startup state must be verified on the assigned workstation if needed. No live connection or acceptance verified.

~~~powershell
(Get-LocalUser -Name 'bob.smith').SID.Value
Get-CimInstance Win32_UserAccount -Filter "Name='bob.smith' AND LocalAccount=True" |
    Select-Object Name,SID
~~~
Open Task Manager (taskmgr), Startup or Startup apps tab, inspect NordVPN's Disabled state for the current user. Do not toggle it. No installation needed.

## Windows defense in depth

Windows has a broad potential attack surface due to installed software, services, settings, and network interfaces. Patching is essential but does not fix every insecure configuration. Authentication identifies an account, authorization checks requested access, and auditing records relevant activities according to policy. Least privilege, application control, credential protection, antivirus, configuration baselines, updates, backups and monitoring complement one another. No single control prevents all compromise.

![Original framed diagrams](Assets/14-Windows-Security.svg)

## Security identifiers

A SID is a variable-length identifier representing a Windows security principal, such as an account or security group. Names can change without changing the SID; deleting and recreating an ordinary account creates a different SID. Identically named local accounts on different computers typically have distinct SIDs. Well-known SIDs intentionally have standard meanings across computers.

Source example: S-1-5-21-674899381-4069889467-2080702030-1002 (Bob). Structure:
| Field | Meaning |
|---|---|
| S | SID string prefix |
| 1 | Revision |
| 5 | NT identifier authority (48-bit field) |
| 21 | Subauthority indicating account-domain SID family |
| 674899381-4069889467-2080702030 | Three subauthorities identifying issuing machine/domain |
| 1002 | Relative identifier within that authority |

Clarification: 21 is not account creation order. RID 1002 or 1003 does not inherently indicate privilege or account type. Some well-known RIDs have specific meanings, e.g. built-in Administrator 500 and Guest 501 in a machine/domain account SID. Authority 5 means NT Authority, not the specific machine; the account-domain prefix distinguishes the machine/domain. Access rights are evaluated against the token and resource security descriptor, not inferred from the numeric SID.

~~~cmd
whoami /user
whoami /groups
whoami /priv
~~~
~~~powershell
Get-LocalUser | Select-Object Name,SID,Enabled
Get-CimInstance Win32_UserAccount -Filter "LocalAccount=True" |
    Select-Object Name,SID
~~~
whoami refers to current token; Get-LocalUser reads local accounts on supported systems; WMI/CIM can query accounts. The example SID in the supplied theory differs from the lab target. Do not publish real personal or enterprise SID inventories.

| Well-known SID | Principal |
|---|---|
| S-1-5-18 | LocalSystem |
| S-1-5-19 | LocalService |
| S-1-5-20 | NetworkService |
| S-1-5-32-544 | Built-in Administrators |
| S-1-5-32-545 | Built-in Users |
| S-1-1-0 | Everyone |

## SAM, ACE, ACL and access tokens

Security Accounts Manager (SAM) stores local account and group information and supports local authentication; it is not a mechanism granting network process execution rights. Active Directory manages domain accounts separately. Local Security Authority (LSA) and LSASS participate in authentication and security policy. A token contains user SID, group SIDs, privileges, integrity level and other security information. Access checks compare applicable token information and requested access to a securable object's descriptor, including DACL and other constraints. An ACE is an individual entry. DACL governs discretionary allow/deny permissions; SACL can describe auditing and other system security information. Audit policy and applicable SACL determine event generation. A null DACL differs from an empty DACL. The former generally allows discretionary access, the latter generally denies access (subject to other rules and privileges). No SAM export, credential collection or access-control changes.

## User Account Control

UAC reduces unnecessary elevated execution. In typical Admin Approval Mode, an administrator uses a filtered token for ordinary work; a request for elevation may prompt for consent, while a standard user may be prompted for authorized administrator credentials or denied according to policy. Secure desktop can isolate prompts. UAC behavior depends on configuration and executable characteristics; it is not a guaranteed malware barrier or robust boundary against all attacks. Do not approve unfamiliar prompts. Read-only policy example:
~~~cmd
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v EnableLUA
~~~
1 generally enabled; 0 disabled (actual operation may depend on restart and policy). No change to UAC.

## Registry recap

The Registry organizes configuration in keys, subkeys and values. The source includes eleven value labels; two pairs are aliases, not distinct binary type IDs.

| Type | Meaning |
|---|---|
| REG_BINARY | Arbitrary bytes |
| REG_DWORD | 32-bit number |
| REG_DWORD_LITTLE_ENDIAN | Alias for REG_DWORD |
| REG_DWORD_BIG_ENDIAN | 32-bit big-endian number |
| REG_EXPAND_SZ | String with expandable environment references |
| REG_LINK | Unicode registry symbolic-link target |
| REG_MULTI_SZ | Multiple null-terminated strings, ending with an additional null |
| REG_NONE | No defined type |
| REG_QWORD | 64-bit number |
| REG_QWORD_LITTLE_ENDIAN | Alias for REG_QWORD |
| REG_SZ | Null-terminated string |

Source shows HKLM with SAM, SECURITY, SYSTEM, SOFTWARE, HARDWARE and BCD-related keys. HKLM is a predefined root, not a single hive file. HARDWARE is volatile and constructed at boot; BCD is boot configuration data, not simply a regular config-directory hive. Major on-disk hive files SAM, SECURITY, SOFTWARE, SYSTEM, DEFAULT reside under %SystemRoot%\System32\config. The historical listing includes Journal, RegBack, systemprofile, TxR, BBI, BCD-Template, COMPONENTS, DRIVERS and ELAM; availability varies. HKCU maps to the current user's loaded profile information; NTUSER.DAT under the user profile is a major user hive, and UsrClass.dat also stores user class registration data. The source's hidden profile listing includes NTUSER.DAT, transaction logs and compatibility junctions. Do not copy, export, manipulate or extract credential material from protected hives. Open regedit only for authorized inspection. See Section 5 for Registry architecture.

## Run and RunOnce startup auditing

Four paths in source (keys, not separate hives):
~~~text
HKLM\Software\Microsoft\Windows\CurrentVersion\Run
HKCU\Software\Microsoft\Windows\CurrentVersion\Run
HKLM\Software\Microsoft\Windows\CurrentVersion\RunOnce
HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce
~~~
Run normally requests execution at user logon; RunOnce requests one-time execution at logon, with documented exceptions and conditions (HKLM RunOnce requires administrator logon after reboot). These are not equivalent to boot-time services. HKLM applies machine-wide; HKCU current user. Registered values are not proof of enabled status or actual process execution. Source examples: SecurityHealth, Realtek audio utility and Greenshot machine-level; OneDrive, OpenVPN GUI and Docker Desktop user-level. They are historical examples, not the actual target inventory.

Read-only checks:
~~~cmd
reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Run"
reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce"
reg query "HKLM\Software\Microsoft\Windows\CurrentVersion\Run"
reg query "HKLM\Software\Microsoft\Windows\CurrentVersion\RunOnce"
reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved\Run"
~~~
StartupApproved data can support enabled/disabled review; its binary format is implementation-specific. Do not assume every non-02 value is disabled or edit the key. Confirm through Task Manager Startup apps or Settings > Apps > Startup. Some startup mechanisms are not represented in Run keys. A disabled startup item may still be installed or running if started manually. The lab answer is NordVPN, not a claim about whether the VPN is currently connected. No startup changes, persistence creation or software disabling.

## Application allowlisting, blocklisting and AppLocker

Allowlisting limits execution to approved applications; blocklisting denies known disallowed applications. Application-control policies can have overlapping allow/deny rules, exceptions and different enforcement scopes. Allowlisting may reduce exposure to unknown software but requires maintained inventory, pilot testing, update planning and exception management. It is not always less work and is not the entirety of Zero Trust.

AppLocker introduced with Windows 7; supported configurations depend on edition/version. Rule collections: executables, scripts, Windows Installer files, DLLs, packaged apps/installers. Rule conditions:
| Condition | Advantage | Limitation |
|---|---|---|
| Publisher | Signed publisher/product/version constraints, easier updates | Requires suitable signature and trusted policy |
| Path | Easy to administer | Writable paths weaken trust |
| File hash | Exact file identity | Updates change hash |

Rules can target users/groups. Audit-only mode records potential impact without enforcing the collection; enforcement blocks disallowed execution. Plan inventory -> audit/pilot -> review events -> test updates/recovery -> approved enforcement -> monitor. Rule collection with no rules is not an unconditional block-all; actual behavior depends on policy, collection and exceptions. AppLocker is distinct from App Control for Business (formerly WDAC). No new policies applied.
~~~powershell
Get-AppLockerPolicy -Effective
Get-WinEvent -LogName 'Microsoft-Windows-AppLocker/EXE and DLL' -MaxEvents 10
~~~
Availability and permissions vary. No audit logs retrieved.

## Local Group Policy and Credential Guard

Group Policy manages computer- and user-level settings in local and domain contexts. Domain GPOs are linked to sites/domains/OUs and apply subject to scope, security filtering, WMI filters, inheritance and precedence; not every machine gets every GPO. gpedit.msc opens local editor on supported editions; Computer Configuration and User Configuration are separate branches. Use policy review rather than changing settings.
~~~cmd
gpresult /r
auditpol /get /category:*
~~~
Source shows Computer Configuration > Administrative Templates > System > Device Guard > Turn On Virtualization Based Security and Credential Guard configuration. Credential Guard uses virtualization-based security to isolate selected credential secrets in an isolated LSA component, not the entire ordinary LSASS process. Requirements/default enablement depend on device and OS version; it does not protect every credential type. Secure Boot and DMA protection are related but distinct protections. Read-only status:
~~~powershell
Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard |
    Select-Object VirtualizationBasedSecurityStatus,SecurityServicesConfigured,SecurityServicesRunning
~~~
Interpret SecurityServicesRunning value 1 as Credential Guard running when present; arrays can contain multiple codes. No Group Policy or VBS changes.

## Microsoft Defender Antivirus

The supplied lesson traces the original Defender antispyware product and its later antivirus role. Modern Microsoft Defender Antivirus integrates with Windows Security; Windows Security is the broader dashboard. Capabilities include real-time scanning, behavior monitoring, cloud-delivered protection, sample submission subject to policy, network inspection, tamper protection and controlled folder access. Controlled folder access protects selected folders from unauthorized writes by untrusted applications; it is not a general memory-protection feature. Antivirus exclusions reduce visibility/protection and should not be created for this exercise. Cloud analysis behavior depends on configured features, connectivity and policy; not every submitted file is necessarily locked. Tamper protection protects certain settings, not all conceivable changes. Historical comparisons to other products and Windows 10 1909 are not current claims. Antivirus is one layer, not a guarantee. No bypass, exclusions, disabling or execution of suspicious payloads.

Source status example:
~~~powershell
Get-MpComputerStatus | findstr "True"
~~~
This text filter omits False values and may hide important context. Prefer structured selection:
~~~powershell
Get-MpComputerStatus |
    Select-Object AMServiceEnabled,AntivirusEnabled,AntispywareEnabled,
        BehaviorMonitorEnabled,IoavProtectionEnabled,IsTamperProtected,
        NISEnabled,OnAccessProtectionEnabled,RealTimeProtectionEnabled,
        AntivirusSignatureLastUpdated
Get-MpPreference | Select-Object EnableControlledFolderAccess,MAPSReporting,SubmitSamplesConsent
Get-NetFirewallProfile | Select-Object Name,Enabled
~~~
Source shows nine True status fields (AMServiceEnabled, AntispywareEnabled, AntivirusEnabled, BehaviorMonitorEnabled, IoavProtectionEnabled, IsTamperProtected, NISEnabled, OnAccessProtectionEnabled, RealTimeProtectionEnabled). They are historical not current observations. Definitions and update timestamps matter. Defender availability/mode may depend on OS and other antivirus. Windows Security protection history and Defender Operational events provide supporting evidence. No live queries or policy changes performed.

## Defensive application to UniTrack and ProTrack-MX

For hypothetical Windows deployments: separate user and service identities, validate ACLs, review startup inventory, use approved application-control policies, preserve endpoint protections, review effective policy and audit events, patch software and test backups. Application roles and sessions are separate from OS security principals. No actual project assessment or configuration changes.

## References

- [Microsoft security identifiers](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers)
- [Well-known SIDs](https://learn.microsoft.com/en-us/windows/win32/secauthz/well-known-sids)
- [Registry value types](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-value-types)
- [Run and RunOnce](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys)
- [AppLocker rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/windows-defender-application-control/applocker/working-with-applocker-rules)
- [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/)
- [Credential Guard configuration and status](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/configure)
- [Controlled folder access](https://learn.microsoft.com/en-us/windows/security/threat-protection/microsoft-defender-atp/enable-controlled-folders)
- [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)
Microsoft SID, Run/RunOnce, AppLocker and Credential Guard references retrieved December 1, 2026; other links provide further reading.

## Questions and Answers

### Question 1 (+20)
Find the SID of the bob.smith user.

~~~text
S-1-5-21-2614195641-1726409526-3792725429-1003
~~~
Verification: (Get-LocalUser -Name 'bob.smith').SID.Value on the assigned workstation. The three public sources below agree. SID is instance-specific; not live verified.

### Question 2 (+20)
What 3rd party security application is disabled at startup for the current user? (The answer is case sensitive).

~~~text
NordVPN
~~~
Verification: inspect Task Manager Startup apps for Disabled state. Run entries alone do not prove disabled status. Three public sources below agree.

Sources retrieved December 1, 2026: [poushali-m](https://github.com/poushali-m/htb-writeups/blob/main/windows-fundamentals/README.md), [4bh1-03](https://github.com/4bh1-03/htb-academy-cjca-writeups/blob/main/Windows%20Fundamentals/README.md), [TheHackerWitch](https://thehackerwitch.com/hackthebox-write-up-windows-fundamentals/). All three explicitly report both values. Normalized ASCII hyphens for SID.

Verification status: published answers corroborated, actual target and platform acceptance pending. Temporary target address and training password excluded. No live commands, account changes, startup changes, security-control changes, installation or earned XP claimed. Next: submit, Mark Complete & Next, Section 15.

# 13 — Examining Group Policy

Module 10 | Section 13/16 | December 1, 2026 | Three questions, 60 displayed XP; acceptance unverified.

[Module index](README.md) · [GPO foundations](Guides/AD-GPO-Foundations-and-Scope.md) · [Precedence](Guides/AD-GPO-Precedence-and-Inheritance.md) · [Refresh and governance](Guides/AD-GPO-Refresh-and-Security.md) · [Tools](Tools/13-AD-Group-Policy-Inspection.md) · [Offline explorer](Assets/13-AD-Group-Policy-Interactive.html)

![Original Group Policy atlas](Assets/13-AD-Group-Policy.svg)

## GPO foundations
Group Policy centrally configures Windows user and computer settings. Local Group Policy exists on Windows, but the graphical editor is not available on every edition. A GPO has a GUID and display name; multiple links can reference one GPO and multiple GPOs can be linked to a site, domain or OU. The Group Policy Container in AD and Group Policy Template in SYSVOL together represent a domain GPO. User and computer settings apply to eligible objects, not directly to groups; security filtering and WMI filters can narrow applicability. Administrative tools include GPMC and GroupPolicy PowerShell module.

Course examples: account password/lockout policies, removable media restrictions, password-protected screen locking, application execution restrictions (including CMD/PowerShell), logging/auditing, software deployment, installation restrictions, logon banners, preventing LM hash storage, startup/shutdown and logon/logoff scripts, and remote desktop session settings. Modern clarification: blocking individual shells is not a complete application-control boundary. RemoteFX screenshot is historical, not a recommendation to enable outdated graphics features.

Historical Windows Server 2008 example in course: seven-character minimum and three of four listed character categories (uppercase, lowercase, numbers, symbols). Minimum length and complexity are separate settings; Windows complexity rules also include name checks and other Unicode alphabetic characters. These are historical examples, not recommended modern password standards. For different domain account password policies, use fine-grained password policies for eligible users/global groups rather than separate OU-linked account policies. Default Domain Policy and Default Domain Controllers Policy are both created with a new domain. Default Domain Policy is normally linked at domain level and used for domain account policies; Default Domain Controllers Policy is linked to Domain Controllers OU for applicable DC baseline settings. The Default Domain Policy is not intrinsically highest precedence for every setting.

## Processing and precedence
Normal order is LSDOU: Local, Site, Domain, parent OU, child OU. Later applicable conflicting settings generally win; exact behavior depends on policy extension and setting. Site policies can define location-specific resources; domain policies organization-wide settings; parent/child OUs more specific configuration. On a single container, enabled links with higher numeric order process before lower numbers; link order 1 has highest precedence there. Course Corp OU example: Disallow LM Hash (1), Block Removable Media (2), Disable Guest Account (3). These may control distinct settings and therefore coexist. A child OU policy may override an earlier applicable conflicting setting, not every setting in an earlier GPO.

Enforced is a link property (formerly No Override), not an intrinsic property of the GPO. An applicable enforced ancestor link cannot be overridden by conflicting descendant links and survives Block Inheritance. Block Inheritance on a domain/OU excludes ordinary inherited links, not locally linked GPOs; enforced ancestor links remain. Filtering, disabled links, disabled sections and setting-specific behavior still matter. Multiple enforced links require actual precedence analysis; Default Domain Policy has no special universal override solely because of its name. Computer and user settings usually have separate scopes; when a setting has both variants, behavior depends on that setting, not a universal computer-always-wins rule. Loopback processing is a supplementary concept: merge combines ordinary user policy with computer-location user settings (latter higher priority); replace uses computer-location user settings instead of ordinary user-location list. Use modeling and actual resultant policy to verify.

## Refresh behavior
Course expected base interval is 90 minutes; Microsoft specifies a random additive offset of 0–30 minutes, not plus/minus 30. Default background client refresh is normally 90–120 minutes; DCs refresh computer policy every five minutes. Initial policy processing also occurs at startup/logon, and some settings require foreground processing or restart/logoff. Replication and connectivity affect availability, so 120 minutes is not a guaranteed rollout SLA. Configure refresh interval in Computer Configuration > Policies > Administrative Templates > System > Group Policy > Set Group Policy refresh interval for computers. Course screenshot shows range 0–44640 minutes and offset 0–1440 minutes; do not set aggressive intervals without testing. Regular gpupdate refreshes policy; gpupdate /force reapplies all applicable policy settings, not just changed ones. It may have real configuration effects and prompt for restart/logoff. No refresh executed.

## Security and change governance
Because one policy may affect many computers, GPO permissions and link management are sensitive. Unauthorized editing, ownership or DACL changes can undermine domain configuration, including remote access, accounts, scripts and scheduled tasks. The course's BloodHound graph describes broad identities associated with GenericWrite, WriteOwner and WriteDacl over a Disconnect Idle RDP GPO. Treat this as an illustrative risk, not a verified live path. The graph's depiction of Domain Users and Authenticated Users should not be read as an ordinary configurable nested group: Authenticated Users is a special identity assigned by authentication. Audit GPO edit/ownership/ACL delegation, link permissions, SYSVOL and AD replication consistency, affected scope and change approvals. Monitor directory object changes (e.g. 5136 where configured), GroupPolicy operational logs and authorized configuration baselines. Review GPO changes in staging, test resultant policy, backup and plan recovery. No exploitation, policy editing, account manipulation or live collection.

## Optional authorized inspection
On owned Windows or an approved lab:
~~~powershell
gpresult /r
gpresult /scope computer /r
gpresult /scope user /r
gpresult /h "$env:TEMP\GPResult.html"
Get-WinEvent -LogName 'Microsoft-Windows-GroupPolicy/Operational' -MaxEvents 10 |
    Select-Object TimeCreated,Id,LevelDisplayName
~~~
/r gives summary resultant policy, /scope chooses user or computer, /h writes a local report that may contain sensitive details. Event log access depends on permissions. Authorized domain administration with GroupPolicy module:
~~~powershell
Get-GPO -All | Select-Object DisplayName,Id,GpoStatus
Get-GPInheritance -Target 'OU=Computers,DC=corp,DC=example'
~~~
Names are fictional. gpupdate and gpupdate /force are reference commands that apply policy; not read-only, not executed or required. No installations, policy refresh or configuration changes.

## Questions and Answers
Three course-supported answers supplied privately. Independent review: normal client background policy refresh has a 90-minute base; domain policy normally follows site policy; Default Domain Policy is one of the two automatically created domain GPOs. Exact copied assessment prompts omitted from public documentation because publication eligibility remains unverified. No mandatory lab. Next: submit, Mark Complete & Next, Section 14.

## References
- [Microsoft Group Policy processing](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing)
- [Group Policy scope](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
- [GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Group Policy background refresh](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/policy/background-refresh-of-group-policy)
- [gpupdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate)
- [Loopback processing](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/loopback-processing-of-group-policy)
- [Fine-grained password policies](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies)
- [Modeling and results](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-modeling-results)
Course basis: learner-supplied HTB Section 13. Microsoft references checked December 1, 2026.

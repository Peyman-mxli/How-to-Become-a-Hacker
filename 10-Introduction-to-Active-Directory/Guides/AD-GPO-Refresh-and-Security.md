# Refresh and security governance

[Lesson](../13-Examining-Group-Policy.md)

## Refresh behavior
Course expected base interval is 90 minutes; Microsoft specifies a random additive offset of 0–30 minutes, not plus/minus 30. Default background client refresh is normally 90–120 minutes; DCs refresh computer policy every five minutes. Initial policy processing also occurs at startup/logon, and some settings require foreground processing or restart/logoff. Replication and connectivity affect availability, so 120 minutes is not a guaranteed rollout SLA. Configure refresh interval in Computer Configuration > Policies > Administrative Templates > System > Group Policy > Set Group Policy refresh interval for computers. Course screenshot shows range 0–44640 minutes and offset 0–1440 minutes; do not set aggressive intervals without testing. Regular gpupdate refreshes policy; gpupdate /force reapplies all applicable policy settings, not just changed ones. It may have real configuration effects and prompt for restart/logoff. No refresh executed.

## Security and change governance
Because one policy may affect many computers, GPO permissions and link management are sensitive. Unauthorized editing, ownership or DACL changes can undermine domain configuration, including remote access, accounts, scripts and scheduled tasks. The course's BloodHound graph describes broad identities associated with GenericWrite, WriteOwner and WriteDacl over a Disconnect Idle RDP GPO. Treat this as an illustrative risk, not a verified live path. The graph's depiction of Domain Users and Authenticated Users should not be read as an ordinary configurable nested group: Authenticated Users is a special identity assigned by authentication. Audit GPO edit/ownership/ACL delegation, link permissions, SYSVOL and AD replication consistency, affected scope and change approvals. Monitor directory object changes (e.g. 5136 where configured), GroupPolicy operational logs and authorized configuration baselines. Review GPO changes in staging, test resultant policy, backup and plan recovery. No exploitation, policy editing, account manipulation or live collection.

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
# Group Policy precedence and inheritance

[Lesson](../13-Examining-Group-Policy.md)

## Processing and precedence
Normal order is LSDOU: Local, Site, Domain, parent OU, child OU. Later applicable conflicting settings generally win; exact behavior depends on policy extension and setting. Site policies can define location-specific resources; domain policies organization-wide settings; parent/child OUs more specific configuration. On a single container, enabled links with higher numeric order process before lower numbers; link order 1 has highest precedence there. Course Corp OU example: Disallow LM Hash (1), Block Removable Media (2), Disable Guest Account (3). These may control distinct settings and therefore coexist. A child OU policy may override an earlier applicable conflicting setting, not every setting in an earlier GPO.

Enforced is a link property (formerly No Override), not an intrinsic property of the GPO. An applicable enforced ancestor link cannot be overridden by conflicting descendant links and survives Block Inheritance. Block Inheritance on a domain/OU excludes ordinary inherited links, not locally linked GPOs; enforced ancestor links remain. Filtering, disabled links, disabled sections and setting-specific behavior still matter. Multiple enforced links require actual precedence analysis; Default Domain Policy has no special universal override solely because of its name. Computer and user settings usually have separate scopes; when a setting has both variants, behavior depends on that setting, not a universal computer-always-wins rule. Loopback processing is a supplementary concept: merge combines ordinary user policy with computer-location user settings (latter higher priority); replace uses computer-location user settings instead of ordinary user-location list. Use modeling and actual resultant policy to verify.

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
# Account lifecycle and directory design

[Lesson 14](../14-AD-Administration-Guided-Lab-Part-I.md)

| Phase | Action | Evidence |
|---|---|---|
| Authorize | Identify domain, scope, work order | Correct session and OU |
| Onboard | Create user, UPN, email, display name, temporary secret | Exact attributes and enabled state |
| Offboard | Verify disabled identity, review retention, confirm deletion | No match in active search |
| Recover | Verify requester and inspect lockout/password state | LockedOut=False; pwdLastSet=0 if required |
| Organize | Create protected OU, move objects | Exact DN and OU search |
| Authorize resources | Add members to security group | Direct and effective membership |

In my actual exercise the recovery account already met both requirements. No unnecessary unlock or reset was performed. Deletion was explicitly authorized for two disabled accounts; active-search absence does not prove irreversible erasure or replication across all DCs.

## Design distinctions

SAM account name, UPN, email and display name are separate attributes. Use exact object identity and review duplicates. Global Security groups collect same-domain accounts; Domain Local groups can represent resource ACLs (AGDLP). A group grants no access without a permission assignment. OU membership and group membership are independent. OU protection mitigates accidental deletion but is not an absolute security boundary.

## Secure onboarding and offboarding

The lab used one temporary secret for three accounts as a training shortcut. In production use unique temporary credentials, secure delivery, least privilege and audit logging. Never write passwords to public Git or command history. Require password change at first logon where supported. Inspect pwdLastSet and PasswordNeverExpires instead of relying solely on blank PasswordLastSet. Check service dependencies, retention, legal hold, manager approval, recovery options and replication before irreversible offboarding. Handle partial failures without blindly rerunning provisioning.

## Review
Why inspect before changing? To avoid wrong-object changes and unnecessary mutations. Why separate groups and OUs? They serve distinct authorization and policy/delegation purposes.

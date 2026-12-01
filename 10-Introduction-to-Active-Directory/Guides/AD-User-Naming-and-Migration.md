# User naming attributes and migration

[Lesson](../09-User-and-Machine-Accounts.md)

## Naming and identity

| Attribute | Fictional example | Purpose |
|---|---|---|
| userPrincipalName | alex@corp.example | User logon name; email-like, not necessarily mailbox address |
| objectGUID | 550e8400-e29b-41d4-a716-446655440000 | 128-bit object identifier stable for the same object under rename/move |
| sAMAccountName | alex | Legacy-compatible logon name |
| objectSid | S-1-5-21-111111111-222222222-333333333-1101 | Principal identity for authorization |
| sIDHistory | Prior SID(s), if present | Migration-related previous identifiers; review retained access |

The course's expected stable identifier is ObjectGUID. The GUID value is stable for the same object through rename and ordinary move. Deleted objects may be retained during deletion lifecycle, but deletion is not permanent lookup availability; a newly created account with the same name gets a new GUID and SID. Cross-domain migration may assign a new SID and preserve the former SID in sIDHistory. The object's SID identifies the principal, not the complete group membership list; the token includes applicable group SIDs. UPN is often email-like, but need not match email. The supplied Get-ADUser output demonstrates DistinguishedName, Enabled, GivenName, Name, ObjectClass, ObjectGUID, SamAccountName, SID, Surname and UserPrincipalName. Original example uses fictional names/IDs rather than source instance values.

[Microsoft naming attributes](https://learn.microsoft.com/en-us/windows/win32/ad/naming-properties)

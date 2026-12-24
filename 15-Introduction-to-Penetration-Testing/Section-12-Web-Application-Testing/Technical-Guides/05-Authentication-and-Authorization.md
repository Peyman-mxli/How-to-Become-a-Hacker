# Authentication and object authorization

[Classroom](../README.md)

Authentication establishes identity; authorization checks permission for a particular operation and object. An authenticated user may have no permission to edit another user's data. Server-side controls should fail closed and follow least privilege. Browser-hidden buttons are a usability feature, not an access control.

| Fictional identity | Object | Expected policy |
|---|---|---|
| Anonymous | Private course record | Deny |
| Learner A | Own record | Allow read |
| Learner A | Learner B record | Deny |
| Instructor | Assigned record | Allow read |
| Instructor | Unassigned record | Deny |

Use strong appropriate password hashing, MFA when applicable, protected recovery, generic failure responses and rate controls. Integration with an identity provider does not remove the requirement to enforce authorization in your own application. Test anonymous, authorized and unauthorized cases in a permitted synthetic environment; check the backend result, not just UI presence. Do not guess credentials or use real student data. See [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) and [WSTG](https://owasp.org/www-project-web-security-testing-guide/).

# Independent Group Policy configuration reference

[Lesson 14](../14-AD-Administration-Guided-Lab-Part-I.md)

Copy an existing policy rather than modifying it for unrelated departments. Confirm distinct GPO identifiers and inspect the copy's filtering and scope. In Group Policy Management select the new object, right-click Edit, and verify the editor title.

| GPO editor path (under Policies) | Setting | Example value |
|---|---|---|
| Computer > Windows Settings > Security Settings > Account Policies > Password Policy | Password history | 24 |
| Same | Maximum age | 0 days |
| Same | Minimum age | 1 day |
| Same | Minimum length | 14 |
| Same | Complexity | Enabled |
| Same | Reversible encryption | Disabled |
| User > Administrative Templates > System | Prevent access to the command prompt | Disabled |
| Same | Don't run specified Windows applications | Not Configured; unchanged |
| User > Administrative Templates > Windows Components > Windows PowerShell | Turn on Script Execution | Enabled; local and remote signed scripts |
| Computer > Windows Settings > Security Settings > Local Policies > Security Options | Interactive logon title and text | Preserve existing defined values |
| Computer > Administrative Templates > System > Removable Storage Access | All Removable Storage classes: Deny all access | Enabled |

For each password property select Define this policy setting and save. Windows suggested minimum age 30 after setting maximum age 0; I then set minimum age to 1 and checked all six saved values. These numerical values and RemoteSigned were independently chosen examples, not course-mandated values or a universal baseline.

RemoteSigned is not application allowlisting or a security boundary. Machine execution policy overrides user policy. A Disabled negative CMD policy produced a registry deletion instruction, not necessarily a DWORD zero. Preserve unrelated application controls. Computer settings need a computer in policy scope; user settings need users in scope (or applicable loopback). Domain-user password requirements are domain policy or fine-grained PSOs, not an OU-linked account policy. Do not create a PSO without explicit authorization.

Link to the intended OU only, verify enabled state and inspect inherited/enforced links. Do not edit inherited policies merely to force an example to work. Effective policy must be tested on the appropriate workstation.

[Microsoft GroupPolicy module](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/) · [Execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)

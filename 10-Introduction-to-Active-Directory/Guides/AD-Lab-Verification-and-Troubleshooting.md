# Verification and troubleshooting

[Lesson 14](../14-AD-Administration-Guided-Lab-Part-I.md)

## Evidence ladder
1. Command returns success: confirms execution without a reported terminating error, not all downstream effects.
2. Independent readback: verify account attributes, membership, object DN and GPO link.
3. Saved policy inspection: GUI and Get-GPRegistryValue show configuration.
4. Resultant policy: inspect policy processing under intended computer/user identity.
5. Behavioral test: confirm actual permitted/blocked action in scope.

The learner supplied actual terminal and GUI evidence through level 3. Levels 4–5 are pending for the workstation. The final combined PowerShell command reused a table format that hid some columns; separate earlier evidence is retained, and a repeat with explicit Format-List is recommended.

## Observed findings
| Finding | Resolution |
|---|---|
| Recovery account already unlocked and pwdLastSet=0 | No mutation |
| PasswordLastSet blank | Inspect raw pwdLastSet |
| Maximum age 0 suggested minimum age 30 | Set chosen minimum age 1 |
| Copy already contains logon warning | Preserve both title and text |
| DisableCMD state Delete | Correctly records removal of registry value |
| HTML report opens legacy browser with security warning | Close browser; inspect GPO directly |
| Six inherited links include an enforced original banner | Inspect inheritance; do not assume child link always wins |

The report was generated but full report content was not inspected. Registry readback showed EnableScripts=1, ExecutionPolicy=RemoteSigned, Deny_All=1. The OU link was enabled, non-enforced and order 1. Original and copied GPO IDs differed. No separate DNS validation or client enforcement test was performed. No browser protection was lowered.

## Next verification
On an authorized joined client, inspect actual domain and secure channel; on a management host verify the AD computer DN; refresh policy only where authorized, then examine gpresult /r and a local HTML resultant-policy report. Test as the intended user rather than assuming administrator experience is representative. Distinguish inherited links from effective settings; verify GPO filtering, replication and computer/user sides. Never use a domain controller as a substitute test workstation.

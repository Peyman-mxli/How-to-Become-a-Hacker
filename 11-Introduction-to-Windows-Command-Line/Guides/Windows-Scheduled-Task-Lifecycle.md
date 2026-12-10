# Scheduled task lifecycle

## Create, change, run and delete

SCHTASKS /create uses /sc (schedule type), /tn (unique task name/path) and /tr (action executable plus arguments). The lesson calls /tr a trigger; /sc specifies the schedule and /tr specifies the action. /mo modifies frequency, /st sets start time, /rl selects LIMITED or HIGHEST subject to permissions, /z removes a task when its schedule is completed. /s, /u, /p concern remote administration; /ru and /rp specify the run-as account and associated password. Do not place passwords in shell history or command-line logs. Avoid privileged or boot/logon callback tasks in this exercise.

The source discusses suspicious startup callbacks and a changed principal; the displayed resulting principal is inconsistent with the requested account, and a password hash is not interchangeable with a plaintext password. No such recipe, credential or callback destination is reproduced. From a defensive perspective review triggers, action paths, principals, file permissions, task history and expected baselines. A success message for registration is not proof the action ran.

## Harmless one-time lab (executed and verified December 10, 2026)

Use only the assigned lab, logged in as its standard training account. Choose an unused task name and a future time on the lab clock. Check first:
```cmd
schtasks /query /tn "HTB-S10-Training"
time /t
```
The lab clock showed 15:20, so the learner registered the following one-time benign local task at 23:55. Substitute a valid future time, and do not overwrite an existing task. The action runs cmd.exe /c exit 0, a harmless process exit; /it requires the logged-in task user, /rl LIMITED requests limited execution.
```cmd
schtasks /create /sc ONCE /st 23:55 /tn "HTB-S10-Training" /tr "cmd.exe /c exit 0" /it /rl LIMITED
schtasks /query /tn "HTB-S10-Training" /v /fo LIST
schtasks /change /tn "HTB-S10-Training" /DISABLE
schtasks /change /tn "HTB-S10-Training" /ENABLE
schtasks /run /tn "HTB-S10-Training"
schtasks /query /tn "HTB-S10-Training" /v /fo LIST
schtasks /delete /tn "HTB-S10-Training"
schtasks /query /tn "HTB-S10-Training"
```
Only delete the newly created task after confirming its identity. Answer Y at the deletion confirmation. /f suppresses confirmation; omit it for practice. /run requests immediate execution with the registered principal/action, without changing next run time. /end terminates instances of a named task; deletion unregisters it and does not necessarily terminate a running program. Last Result 0 for the chosen exit action after an updated timestamp would indicate successful completion; 267011 means not yet run. If permissions fail, document the restriction and use read-only inventory rather than escalating or changing policies.

## Verified practical evidence

On December 10, 2026 the learner completed the authorized lab through WSL2 OpenVPN and FreeRDP 3. The tunnel and RDP TCP connectivity were confirmed; the older xfreerdp executable was absent but xfreerdp3 was already installed. Remote CMD and the expected lab hostname were confirmed. The RDP certificate differed from the cached certificate; independent verification of the new certificate was not evidenced. Read-only task enumeration succeeded; lab time was 15:20, and the training task name was confirmed absent before creation. Registration at 23:55 succeeded under the standard training account with interactive-only logon and requested LIMITED run level. Verbose query showed Ready, Enabled, One Time Only, the intended benign action and Last Result 267011. Disable and enable requests both returned success; no separate disabled-state query was captured. Manual run was requested successfully. A second verbose query showed Last Run Time 15:28:13 on December 10 and Last Result 0, with next scheduled time unchanged. Deletion succeeded after explicit confirmation; a separate query returned 'The system cannot find the file specified.' All 11 practical milestones are evidenced by learner terminal output. No system task, security policy or privileged principal was modified. Automatic trigger execution was not tested; manual execution and cleanup were verified.

## Assessment status

One conceptual question (+30 XP) and one practical acknowledgment (+30 XP). Both responses supplied privately, and the practical requirement is verified from learner output. Platform submission acceptance and earned XP are not independently confirmed. Section 9's sc.exe answer format was rejected; the alternative sc was suggested but acceptance was not separately shown. Public notes exclude exact assessment responses, credentials, temporary endpoints and certificate fingerprints. Next: submit the responses, mark complete, then provide the actual PowerShell lesson.

- [Microsoft Schtasks commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks)
- [Query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-query)
- [Create](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-create)
- [Change](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-change)
- [Run](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-run)
- [Delete](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-delete)
- [Task triggers](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-triggers)
- [Result constants](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-error-and-success-constants)

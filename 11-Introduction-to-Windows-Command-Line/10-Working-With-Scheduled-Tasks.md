# 10 — Working With Scheduled Tasks

December 10, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](09-Managing-Services.md)

## Task Scheduler and trigger concepts

Task Scheduler registers actions for automatic or requested execution. A task defines triggers, actions, a principal, conditions and settings. A trigger starts eligibility to run, not a guarantee of execution. The eleven course trigger categories are system event, one-time, daily, weekly, monthly, monthly day-of-week, idle, registration, boot, logon and session-state change. Not every trigger is directly exposed by the basic SCHTASKS create syntax. The supplied attacker scenario describes abuse of scheduled tasks for persistent callbacks and privileged execution; treat this as a defensive risk, not a practical recipe. A scheduled network connection alone does not prove a remote shell, successful execution or evasion.

## Read-only inventory

```cmd
schtasks /?
schtasks /query
schtasks /query /v /fo LIST
schtasks /query /fo CSV /nh
schtasks /query /tn "TrainingReport" /v /fo LIST
```
| Parameter | Meaning |
|---|---|
| /query | Enumerate accessible tasks |
| /fo | TABLE, LIST or CSV format |
| /v | Verbose details |
| /nh | Suppress headers in TABLE or CSV |
| /tn | Task name/path |
| /s | Authorized remote computer name or address |
| /u and /p | Remote command authentication, not the task's run-as identity |

The Microsoft query syntax uses a computer name or address for /s; the course's mandatory double-backslash claim is not a universal requirement. Access controls restrict visibility. Inspect specific tasks rather than publishing a full inventory with sensitive action arguments.

| Verbose field | Interpretation |
|---|---|
| HostName, Folder, TaskName | Host and registered task identity |
| Next Run Time, Status | Schedule and current state |
| Last Run Time, Last Result | Evidence of previous execution |
| Author, Run As User, Logon Mode | Registration author and execution identity/context |
| Task To Run, Start In, Comment | Configured action, working directory and description |
| Scheduled Task State | Enabled or disabled |
| Idle Time, Power Management | Conditions |
| Delete Task If Not Rescheduled | Cleanup setting |
| Stop Task If Runs X Hours and X Mins | Execution limit |
| Schedule Type, Start Time/Date, End Date, Days, Months | Trigger properties |
| Repeat fields | Interval, duration, end and stop behavior |

The historical course example shows Ready, N/A next run, startup trigger and Last Result 267011. Decimal 267011 equals 0x41303 (SCHED_S_TASK_HAS_NOT_RUN); Ready means registered and eligible, not proof of prior execution. The 1999 timestamp is historical sample data, not a real confirmed run. The example's command line may not work as described because a CMD action ordinarily needs /c to execute a command.

## Create, change, run and delete

SCHTASKS /create uses /sc (schedule type), /tn (unique task name/path) and /tr (action executable plus arguments). The lesson calls /tr a trigger; /sc specifies the schedule and /tr specifies the action. /mo modifies frequency, /st sets start time, /rl selects LIMITED or HIGHEST subject to permissions, /z removes a task when its schedule is completed. /s, /u, /p concern remote administration; /ru and /rp specify the run-as account and associated password. Do not place passwords in shell history or command-line logs. Avoid privileged or boot/logon callback tasks in this exercise.

The source discusses suspicious startup callbacks and a changed principal; the displayed resulting principal is inconsistent with the requested account, and a password hash is not interchangeable with a plaintext password. No such recipe, credential or callback destination is reproduced. From a defensive perspective review triggers, action paths, principals, file permissions, task history and expected baselines. A success message for registration is not proof the action ran.

## Harmless one-time lab (planned, not executed)

Use only the assigned lab, logged in as its standard training account. Choose an unused task name and a future time on the lab clock. Check first:
```cmd
schtasks /query /tn "HTB-S10-Training"
time /t
```
For example, if the lab time is before 23:55, the following illustrates registration of a one-time benign local task. Substitute a valid future time, and do not overwrite an existing task. The action runs cmd.exe /c exit 0, a harmless process exit; /it requires the logged-in task user, /rl LIMITED requests limited execution.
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

## Assessment status

One conceptual true/false question (+30 XP) and one practical task (+30 XP) with a completion acknowledgment explicitly specified by the lesson. The conceptual answer was supplied privately; practical work remains pending. The supplied Section 10 interface shows no spawned target and specifically requests RDP. Do not assume a previous SSH endpoint is still active or suitable. Await the current assigned IP, connect through the authorized Academy network, and verify the task exercise. Section 9's answer format sc.exe was explicitly rejected; sc was suggested, but its acceptance was not separately shown. Section 10 upload shows advancement, not verified prior acceptance or rewards. No Section 10 commands executed, no tasks or security changes made. Public documentation omits exact assessment responses, credentials and temporary endpoints. Next source topic: PowerShell.

## Learning aids

![Eight original panels](Assets/10-Scheduled-Tasks.svg)

- [Inventory and triggers](Guides/CMD-Scheduled-Task-Inventory.md)
- [Safe lifecycle practice](Guides/Windows-Scheduled-Task-Lifecycle.md)
- [Command reference](Tools/10-Scheduled-Task-Commands.md)
- [Three offline views](Assets/10-Scheduled-Tasks-Interactive.html) — browser functionality not independently tested.

## References

- [Microsoft Schtasks commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks)
- [Query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-query)
- [Create](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-create)
- [Change](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-change)
- [Run](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-run)
- [Delete](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-delete)
- [Task triggers](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-triggers)
- [Result constants](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-error-and-success-constants)

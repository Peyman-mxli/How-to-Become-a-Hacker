# Scheduled task inventory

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

- [Microsoft Schtasks commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks)
- [Query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-query)
- [Create](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-create)
- [Change](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-change)
- [Run](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-run)
- [Delete](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-delete)
- [Task triggers](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-triggers)
- [Result constants](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-error-and-success-constants)

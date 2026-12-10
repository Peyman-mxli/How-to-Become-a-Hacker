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

## Verified practical evidence

On December 10, 2026 the learner completed the authorized lab through WSL2 OpenVPN and FreeRDP 3. The tunnel and RDP TCP connectivity were confirmed; the older xfreerdp executable was absent but xfreerdp3 was already installed. Remote CMD and the expected lab hostname were confirmed. The RDP certificate differed from the cached certificate; independent verification of the new certificate was not evidenced. Read-only task enumeration succeeded; lab time was 15:20, and the training task name was confirmed absent before creation. Registration at 23:55 succeeded under the standard training account with interactive-only logon and requested LIMITED run level. Verbose query showed Ready, Enabled, One Time Only, the intended benign action and Last Result 267011. Disable and enable requests both returned success; no separate disabled-state query was captured. Manual run was requested successfully. A second verbose query showed Last Run Time 15:28:13 on December 10 and Last Result 0, with next scheduled time unchanged. Deletion succeeded after explicit confirmation; a separate query returned 'The system cannot find the file specified.' All 11 practical milestones are evidenced by learner terminal output. No system task, security policy or privileged principal was modified. Automatic trigger execution was not tested; manual execution and cleanup were verified.

One conceptual question (+30 XP) and one practical acknowledgment (+30 XP). Both responses supplied privately, and the practical requirement is verified from learner output. Platform submission acceptance and earned XP are not independently confirmed. Section 9's sc.exe answer format was rejected; the alternative sc was suggested but acceptance was not separately shown. Public notes exclude exact assessment responses, credentials, temporary endpoints and certificate fingerprints. Next: submit the responses, mark complete, then provide the actual PowerShell lesson.

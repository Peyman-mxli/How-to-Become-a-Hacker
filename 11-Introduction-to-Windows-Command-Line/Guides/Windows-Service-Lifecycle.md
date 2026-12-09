# Windows service lifecycle and safe administration

## Service lifecycle and authorized administration

| State | Meaning |
|---|---|
| 1 STOPPED | Not running |
| 2 START_PENDING | Starting |
| 3 STOP_PENDING | Stopping |
| 4 RUNNING | Running |
| 5 CONTINUE_PENDING | Resuming |
| 6 PAUSE_PENDING | Pausing |
| 7 PAUSED | Paused |

The source's Print Spooler illustration progresses from RUNNING to STOP_PENDING to STOPPED, then START_PENDING to RUNNING; the examples include wait hints 0x4e20 (20000 ms) and 0x7d0 (2000 ms). These are estimates, not guaranteed deadlines. The sample PID 34908 is historical only. Start/stop operations can be asynchronous, fail, or be restricted by dependencies, service implementation and access rights. A simulated noncritical TrainingService illustrates the generic lifecycle without changing a real service:

```cmd
sc.exe query TrainingService
sc.exe stop TrainingService
sc.exe query TrainingService
sc.exe start TrainingService
sc.exe query TrainingService
```
These illustrative commands assume a dedicated test service already exists and the operator has explicit authorization. No service is created or altered by this lesson. Do not apply the exercise to critical services or a production system.

The course's attacker-framed examples describe attempted interference with antivirus and Windows Update. Treat them as defensive case studies: access denied was observed for both standard and administrator accounts in the Defender example; advertised NOT_STOPPABLE is not evidence of a particular user's access rights. Protection mechanisms, policy and service ACLs can impose distinct constraints. Do not infer that SYSTEM can always stop Defender. The update example describes stopped/disabled services and start failure 1058, demonstrating a persistent configuration risk; modern update architecture involves more components than two services. A stopped service is not necessarily disabled. Disabling updates or security controls can expose systems to compromise and is not required for either question. Do not reproduce those changes. Restore approved baselines rather than blindly setting all startup modes to automatic. Configuration changes can take effect at different times depending on the field and running service. Inspect current startup policy and dependencies with read-only tools and investigate unauthorized changes.

- [SC query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-query)
- [SC configuration](https://learn.microsoft.com/en-us/windows/win32/services/configuring-a-service-using-sc)
- [Service status structure](https://learn.microsoft.com/en-us/windows/win32/api/winsvc/ns-winsvc-service_status)
- [Service state transitions](https://learn.microsoft.com/en-us/windows/win32/services/service-status-transitions)
- [Service access rights](https://learn.microsoft.com/en-us/windows/win32/services/service-security-and-access-rights)
- [WMIC](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wmic)
- [Windows removed features](https://learn.microsoft.com/en-us/windows/whats-new/removed-features)
- [Tasklist](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist)

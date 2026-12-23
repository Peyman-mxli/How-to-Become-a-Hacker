# Linux and Windows internals

[Classroom](../README.md)

Operating systems manage process lifetimes, virtual memory, identities, file systems, access permissions, devices and network endpoints. Practice mapping a symptom to the subsystem responsible. Linux commands generally operate on files or streams; PowerShell cmdlets often emit typed objects. A Windows access token, NTFS access-control list and Linux mode bits are useful examples of different authorization models, not interchangeable notation.

| Area | Linux concept | Windows concept |
|---|---|---|
| Identity | UID/GID | SID and access token |
| File access | Mode bits, ownership, ACL | NTFS ACL, ownership |
| Background work | Services and processes | Services and scheduled tasks |
| Evidence | System logs and process metadata | Event logs and process objects |

Read-only practice: use `id`, `pwd`, `uname -s` in WSL or `Get-Location`, `Get-Process -Id $PID` in PowerShell. These show local runtime context; WSL describes the Linux environment rather than the Windows host. No elevation is needed for these intended examples. Do not upload real usernames or machine names. Review [Linux fundamentals](../../../03-Linux-Fundamentals/README.md) and [Windows CLI](../../../11-Introduction-to-Windows-Command-Line/README.md). The index records verified scheduled-task lifecycle and other practical evidence, not universal OS mastery.

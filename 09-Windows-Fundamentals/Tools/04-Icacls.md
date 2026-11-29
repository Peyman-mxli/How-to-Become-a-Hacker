# icacls — Windows access control reference

Built in, no installation. [Microsoft documentation](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls) · [Lesson](../03-File-System.md)

~~~cmd
icacls C:\Users
icacls C:\Windows
icacls .
icacls /?
~~~

Output: principal followed by inheritance flags and rights. F full, M modify, RX read/execute, R read, W write, D delete, N none, GR generic read, GE generic execute. OI file inheritance, CI folder inheritance, IO current object excluded, NP limits propagation, I inherited. SYSTEM:(M) and SYSTEM:(OI)(CI)(IO)(F) are separate entries; root Modify differs from descendant Full Control. Actual effective rights depend on other ACEs and security policy.

Optional isolated owned test folder with pre-existing DemoReader account, not the assigned target or system directories:
~~~cmd
mkdir "%TEMP%\NTFS-Lesson-Demo"
icacls "%TEMP%\NTFS-Lesson-Demo"
icacls "%TEMP%\NTFS-Lesson-Demo" /grant "DemoReader:R"
icacls "%TEMP%\NTFS-Lesson-Demo" /grant:r "DemoReader:(OI)(CI)R"
icacls "%TEMP%\NTFS-Lesson-Demo" /remove:g DemoReader
~~~
/grant adds allow rights; /grant:r replaces explicit grant; /remove:g removes allow, /remove:d deny, /remove both. /deny adds explicit deny and removes conflicting explicit allow rights. /inheritancelevel:e enables, :d copies inherited entries as explicit, :r removes them (verify version help). /setowner changes owner; /setintegritylevel sets mandatory integrity label. /T recurses; /C continues on errors; /save and /restore preserve DACLs; /verify checks ACL consistency. Quote arguments containing parentheses. Avoid broad grants and recursive changes. No command execution or ACL modification performed. Homework requires read-only icacls C:\Users only.

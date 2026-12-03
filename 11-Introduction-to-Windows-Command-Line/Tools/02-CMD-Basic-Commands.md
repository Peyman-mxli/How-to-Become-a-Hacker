# CMD inspection and directory navigation

[Section 2](../02-Command-Prompt-Basics.md)

## Reading the prompt and directory output

```text
C:\Users\Learner\Desktop> dir
 Volume in drive C has no label.
 Directory of C:\Users\Learner\Desktop
12/02/2026  09:00 AM    <DIR>          .
12/02/2026  09:00 AM    <DIR>          ..
12/02/2026  09:00 AM    <DIR>          Notes
12/02/2026  09:00 AM                 0 example.txt
12/02/2026  09:00 AM             2,391 shortcut.lnk
               2 File(s)          2,391 bytes
               3 Dir(s)  35,102,117,888 bytes free
```

Synthetic example; not a lab transcript. Prompt shows working directory, > separates it from typed input, dir requests listing. Volume label and serial identify volume; directory header identifies requested path; date and time describe entry metadata, normally last write time in default DIR; <DIR> marks a directory, number marks file size in bytes; dot is current directory and double dot parent. Summary reports files, aggregate file bytes, directory count (including displayed dot entries here), and volume free bytes. A zero-byte file exists but contains no file data. .lnk is a shortcut, not necessarily the target file itself. Course example had six files, two dot entries, 2,391 bytes total and 35,102,117,888 bytes free. The only nonzero-sized listed file accounted for the total. Standard dir may omit hidden/system entries; listing is not proof of complete visibility.

## Optional read-only CMD reference

Run on your own computer or assigned authorized Windows host, not on arbitrary systems.

```cmd
where cmd.exe
echo %ComSpec%
echo %SystemRoot%
dir "%SystemRoot%\System32\cmd.exe"
cd
dir
dir /a
dir /b
dir /w
dir /p
dir /o:n
cd ..
whoami
hostname
ver
```

| Command/parameter | Interpretation |
|---|---|
| where cmd.exe | Find matching executable paths in current directory and PATH. Multiple matches can exist. |
| %ComSpec% | Conventional command interpreter environment variable, not immutable evidence. |
| %SystemRoot% | Windows installation directory; often C:\Windows. |
| cd | Show current directory in CMD without arguments. |
| dir | List directory entries and summary. |
| /a | Include entries according to attributes; without a specific attribute includes hidden/system entries. |
| /b | Bare listing. |
| /w | Wide listing. |
| /p | Pause after each screen. |
| /o:n | Sort by name. |
| cd .. | Navigate to parent directory. |
| whoami / hostname / ver | Report current identity, hostname and Windows version. |

PowerShell resolves "where" as an alias in common installations, so use where.exe cmd.exe there. $env:ComSpec and $env:SystemRoot are the corresponding PowerShell environment-variable expressions. To use actual CMD semantics for listing from PowerShell, invoke cmd.exe /c dir. All outputs are illustrative; these commands were not executed for this lesson.

## References
- [CMD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)
- [DIR](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [CD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [WHERE](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/where)
- [Windows remote management](https://learn.microsoft.com/en-us/windows/desktop/winrm/installation-and-configuration-for-windows-remote-management)
- [PowerShell SSH remoting](https://learn.microsoft.com/en-us/powershell/scripting/learn/remoting/ssh-remoting-in-powershell-core)
- [Windows Recovery Environment](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-recovery-environment--windows-re--technical-reference)
- [BitLocker recovery](https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-recovery-guide-plan)

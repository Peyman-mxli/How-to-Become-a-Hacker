# Windows environment scope

## Environment variables and scope

An environment variable is a named string in a process environment, often derived from OS and user settings. Programs use these values for paths, application configuration and scripts. Windows names are case-insensitive, unlike Linux/macOS. Uppercase and underscores are conventions. Spaces and digits can occur in names; avoid equals signs, empty names and ambiguous shell syntax. The course's statement about names beginning with digits is not a universal Win32 naming restriction; batch positional expansion can create ambiguity.

The lesson contrasts global and local programming contexts. Alice and Bob both see WINDIR as C:\Windows in the example, while a variable Alice creates in her own shell is absent in Bob's independent shell. The secret-like course sample is omitted. Scope is not a security boundary: child processes can inherit values and authorized process inspection or logs can expose them.

| Scope | Lifetime and visibility | Backing store |
|---|---|---|
| System (Machine) | Persistent defaults for machine users and processes | HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment |
| User | Persistent settings for an account | HKCU\Environment |
| Process | Current environment block, normally inherited from parent | Process memory |

Reading inherited machine values normally does not require administrator rights; changing machine defaults usually does. User changes generally require the user's own rights. Access to other processes and registry hives depends on authorization. The source permissions table is simplified, not an absolute guarantee. Children normally inherit a snapshot, not a live link. A child's changes do not change its parent; inherited values may outlive the original shell. Existing parent processes can retain stale settings.

## Reading and expansion

```cmd
set
set SYSTEMROOT
echo %SYSTEMROOT%
echo %WINDIR%
echo %PATH%
```
SET alone lists the current process environment, not every user's settings. SET name filters by prefix. The source's SET %SYSTEMROOT% expands to SET C:\Windows, then searches variable names by that path, hence the failure. Use SET SYSTEMROOT instead. ECHO prints an expanded value. The source's single-directory PATH is a customized example; normally PATH has semicolon-separated directories. Never post an unreviewed environment dump.

## Important variables

| Name | Typical purpose |
|---|---|
| PATH | Semicolon-separated executable search directories |
| OS | Usually Windows_NT, not the exact OS version |
| SYSTEMROOT | Windows directory, commonly C:\Windows |
| WINDIR | Windows directory |
| LOGONSERVER | Reported logon server, not conclusive domain-membership proof |
| USERPROFILE | Current profile directory |
| ProgramFiles | Program directory appropriate to process architecture |
| ProgramFiles(x86) | Usually 32-bit program directory on 64-bit Windows |

SYSTEMROOT is OS-initialized but its process copy is not immutable. Program Files depends on process/OS architecture and installation settings. USERPROFILE need not be under C:\Users. PATH relates to WHERE in Section 7. Collect only required values, redact secrets, and never treat an environment as an encrypted vault.

```cmd
echo %OS%
echo %SYSTEMROOT%
echo %USERPROFILE%
echo %ProgramFiles%
echo %ProgramFiles(x86)%
```
```powershell
$env:OS
$env:SYSTEMROOT
$env:USERPROFILE
$env:ProgramFiles
${env:ProgramFiles(x86)}
Get-ChildItem Env:
```
Braces disambiguate parentheses in PowerShell. Linux uses $NAME and export; Python can read os.environ. Flask configuration can use environment values rather than committing secrets, but authorized inspection may expose process values.

## Assessment status

One mandatory +30 XP question, source-supported answer supplied privately. Section 8 upload shows advancement from Section 7, but acceptance and earned XP were not separately shown. No actual Section 8 commands executed; no registry, PATH or remote configuration changes. Exact assessment answers, credential-like examples and live endpoints excluded. Next: working with services.

- [Microsoft CMD](https://learn.microsoft.com/windows-server/administration/windows-commands/cmd)
- [Microsoft SET](https://learn.microsoft.com/windows-server/administration/windows-commands/set_1)
- [Microsoft SETX](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx)
- [Win32 environment variables](https://learn.microsoft.com/en-us/windows/win32/procthread/environment-variables)
- [PowerShell environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables)
- [.NET SetEnvironmentVariable](https://learn.microsoft.com/en-us/dotnet/api/system.environment.setenvironmentvariable)
- [SETLOCAL](https://learn.microsoft.com/windows-server/administration/windows-commands/setlocal)

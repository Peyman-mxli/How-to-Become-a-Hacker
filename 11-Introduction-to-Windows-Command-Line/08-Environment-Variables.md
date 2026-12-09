# 08 — Environment Variables

December 8, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](07-Finding-Files-and-Directories.md)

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

## Temporary and persistent management

The source creates, changes and clears a DCIP variable containing a sample DC address. Use a harmless custom name and value for independent practice. Check that HTB_S08_PRACTICE does not already exist; if it does, choose another name.

```cmd
set HTB_S08_PRACTICE
set "HTB_S08_PRACTICE=Hello Windows"
echo %HTB_S08_PRACTICE%
set "HTB_S08_PRACTICE=Updated value"
set HTB_S08_PRACTICE
set "HTB_S08_PRACTICE="
set HTB_S08_PRACTICE
```
Quoted assignment avoids accidental trailing spaces. SET modifies the current CMD process. Empty assignment removes the process value; no output on assignment is normal. Children launched afterward normally inherit it.

SETX writes persistent user defaults; /M targets machine scope and requires suitable authorization. Existing processes are not refreshed. Start a fresh shell from an updated parent or use a fresh login; a child of the stale shell may inherit stale values.

```cmd
setx HTB_S08_PRACTICE "Training value"
setx HTB_S08_PRACTICE "Updated training value"
```
Optional persistent examples only, not executed. Inspect the saved user scope independently of the live process:
```powershell
[Environment]::GetEnvironmentVariable('HTB_S08_PRACTICE','User')
$env:HTB_S08_PRACTICE
```
The source presents SETX name "" as removal. Correction: clearing a value is not reliable deletion of its registry entry and does not update the current process. Delete the custom user variable with the Environment Variables GUI or explicit .NET method (only for the practice value you created):
```powershell
[Environment]::SetEnvironmentVariable('HTB_S08_PRACTICE',$null,'User')
Remove-Item Env:HTB_S08_PRACTICE -ErrorAction SilentlyContinue
```
SETX has remote, registry and file modes; remote changes require authorization and are unnecessary here. Microsoft documents a 1024-character assignment limit and expansion of references when modifying existing values. Never casually rewrite PATH with SETX: truncation, duplication and flattened references can break applications. Avoid changing OS variables and machine-wide settings.

Supplemental: SETLOCAL/ENDLOCAL delimit batch-file changes. Percent expansion within parenthesized blocks can occur before execution. PowerShell Env: is process-scoped; use explicit .NET User/Machine targets for persistence.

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

## Learning aids

![Eight original panels](Assets/08-Environment-Variables.svg)

- [Scope and inheritance](Guides/Windows-Environment-Scope.md)
- [Managing variables](Guides/CMD-Environment-Variable-Management.md)
- [Command reference](Tools/08-Environment-Commands.md)
- [Three offline views](Assets/08-Environment-Interactive.html) — browser functionality not independently tested.

## References

- [Microsoft CMD](https://learn.microsoft.com/windows-server/administration/windows-commands/cmd)
- [Microsoft SET](https://learn.microsoft.com/windows-server/administration/windows-commands/set_1)
- [Microsoft SETX](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx)
- [Win32 environment variables](https://learn.microsoft.com/en-us/windows/win32/procthread/environment-variables)
- [PowerShell environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables)
- [.NET SetEnvironmentVariable](https://learn.microsoft.com/en-us/dotnet/api/system.environment.setenvironmentvariable)
- [SETLOCAL](https://learn.microsoft.com/windows-server/administration/windows-commands/setlocal)

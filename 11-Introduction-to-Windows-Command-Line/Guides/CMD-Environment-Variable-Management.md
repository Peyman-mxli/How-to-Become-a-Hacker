# CMD environment variable management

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

- [Microsoft CMD](https://learn.microsoft.com/windows-server/administration/windows-commands/cmd)
- [Microsoft SET](https://learn.microsoft.com/windows-server/administration/windows-commands/set_1)
- [Microsoft SETX](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx)
- [Win32 environment variables](https://learn.microsoft.com/en-us/windows/win32/procthread/environment-variables)
- [PowerShell environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables)
- [.NET SetEnvironmentVariable](https://learn.microsoft.com/en-us/dotnet/api/system.environment.setenvironmentvariable)
- [SETLOCAL](https://learn.microsoft.com/windows-server/administration/windows-commands/setlocal)

# reg.exe — Windows Registry CLI

Built in. [Microsoft reg](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg) · [query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg-query) · [add](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg-add) · [delete](https://learn.microsoft.com/windows-server/administration/windows-commands/reg-delete) · [Lesson](../05-Windows-Registry.md)

~~~cmd
reg /?
reg query /?
reg query "HKCU\Software\HTB-Academy" /v CourseName
~~~
QUERY reads; ADD creates/updates; DELETE removes; COPY copies; SAVE/RESTORE handle binary backups; LOAD/UNLOAD mount/unmount saved hives; COMPARE compares; EXPORT/IMPORT transfer text .reg entries; FLAGS handles applicable key flags. Exit 0 success, 1 failure; COMPARE 2 differences. CMD echo %ERRORLEVEL%; PS $LASTEXITCODE.

Query /v named, /ve default, /s recursive, /se one-character multi-string delimiter, /f search, /k keys, /d data, /c case-sensitive, /e exact, /t type, /z verbose numeric type, /reg:32 and /reg:64 views. Remote query supports eligible HKLM/HKU paths and authorized configured service. Avoid unrestricted searches.

Fresh owned disposable practice key only; first query to avoid overwriting an existing key:
~~~cmd
reg query "HKCU\Software\HTB-Academy"
reg add "HKCU\Software\HTB-Academy" /v CourseName /t REG_SZ /d "Windows Fundamentals"
reg add "HKCU\Software\HTB-Academy" /v LabComplete /t REG_DWORD /d 1
reg add "HKCU\Software\HTB-Academy" /v CreatedBy /t REG_SZ /d "reg.exe" /f
reg add "HKCU\Software\HTB-Academy" /v LabComplete /t REG_DWORD /d 0 /f
reg query "HKCU\Software\HTB-Academy"
reg export "HKCU\Software\HTB-Academy" "%TEMP%\HTB-Academy-practice.reg"
reg delete "HKCU\Software\HTB-Academy" /v CreatedBy
reg delete "HKCU\Software\HTB-Academy"
~~~
/v name, /t type, /d data, /f bypass confirmation. The last commands delete only the deliberately created test entries; do not run against existing unrelated keys. Review paths. Imports change settings; exports are not full system backups. PowerShell Get-ItemProperty and Get-ItemPropertyValue can query the registry provider. No real execution performed.

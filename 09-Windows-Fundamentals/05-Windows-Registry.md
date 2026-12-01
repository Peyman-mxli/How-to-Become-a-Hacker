# 05 — Windows Registry

Module 09 | Section 5/15 | November 30, 2026 | Four mandatory questions, +20 each displayed; acceptance pending.

[Module index](README.md) · [Registry architecture](Guides/Windows-Registry-Architecture.md) · [Registry permissions and UAC](Guides/Registry-Permissions-and-UAC.md) · [reg.exe reference](Tools/06-Reg-Exe.md) · [Offline practice simulator](Assets/05-Registry-Interactive.html)

## Mandatory answers first

0x0; HKEY_CURRENT_USER; REG_DWORD; REG_MULTI_SZ. Supplied Section 5 states EnableLUA=0 disables UAC and shows the DWORD hexadecimal query format; Microsoft confirms policy meaning. Other answers follow directly from the supplied hive and type tables. No live modification, query, acceptance or earned XP verified. The exact exercise is restricted to the authorized Academy target; leave UAC enabled on personal and production systems.

## Registry architecture

Windows and applications store small structured configuration data in the Registry, including user profiles, hardware, software, services, security policies and OS settings. Settings can influence application launch at sign-in, service startup and security behavior. Administrators use it for configuration, troubleshooting and deployment. Incorrect modifications can damage applications or Windows. Inspect first, record original values, obtain authorization and use a disposable lab or an isolated practice key.

![Original framed Registry visual panels](Assets/05-Registry.svg)

A key is a container; a subkey is nested beneath another key; a value consists of name, type and data. The supplied example is HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion: HKLM is the predefined root; SOFTWARE is a key; Microsoft, Windows and CurrentVersion form the descending path. Registry Editor displays selected key values in the right pane. The lesson calls the five roots hives; technically Microsoft calls them predefined keys, some of which expose aliases or merged views. A hive is a logical group of keys/subkeys/values with supporting files.

| Root | Abbreviation | Purpose |
|---|---|---|
| HKEY_CURRENT_USER | HKCU | Settings for the current user; maps to the corresponding loaded user profile |
| HKEY_LOCAL_MACHINE | HKLM | Machine-wide hardware, software, OS and policy configuration |
| HKEY_CLASSES_ROOT | HKCR | File association and class registration, merged view of per-user and machine class registrations |
| HKEY_USERS | HKU | Loaded user profile hives, commonly identified by SID |
| HKEY_CURRENT_CONFIG | HKCC | Alias for current hardware profile under HKLM |

HKCU changes normally affect only the current user; HKLM commonly requires elevated privileges. Exact access depends on key ACL and token. HKU is not necessarily a list of every account on disk. HKCR is not a separate physical hive for every value. On x64 systems some keys have different 32-bit and 64-bit views; not all keys are redirected.

| Type | Representation | Original example |
|---|---|---|
| REG_SZ | String | Windows Fundamentals |
| REG_DWORD | 32-bit integer | 1 = 0x1 |
| REG_QWORD | 64-bit integer | 1099511627776 |
| REG_MULTI_SZ | Multiple null-terminated strings with final empty string | Admin, Teacher, Student |
| REG_BINARY | Raw bytes | DE AD BE EF |
| REG_EXPAND_SZ | Expandable text containing environment variables | %SystemRoot%\Logs |
| REG_NONE | No defined type | Application-specific data |

DWORD is four bytes: 0 through 4294967295 if interpreted unsigned. 255 = 0xFF and 1 = 0x1. QWORD is eight bytes. The type alone does not determine a setting's meaning: an application interprets its data. REG_MULTI_SZ is not just a comma-delimited REG_SZ.

## Registry Editor GUI

Run regedit from Start or Win+R. The left pane shows hierarchy; right pane displays Name, Type and Data; address bar identifies the selected key. Expand keys with arrows or paste a full path. The supplied practice procedure: navigate HKCU\Software, create HTB-Academy using New > Key, create CourseName as String Value and enter Windows Fundamentals; create LabComplete as DWORD (32-bit), data 1. Double-click to modify. Delete requires confirmation but does not check application dependencies. Use a fresh uniquely named key if HTB-Academy already exists. No real settings or system policies are changed by the practice example. The original supplied screenshots/recording are described, not copied. The offline simulator models the practice exercise in browser memory.

## reg.exe command reference

Built in, no downloads or additional installation.

~~~cmd
reg /?
reg query /?
~~~

| Operation | Purpose |
|---|---|
| QUERY | Read keys and values |
| ADD | Create or modify entries |
| DELETE | Remove values or keys |
| COPY | Copy keys and values |
| SAVE | Save hive data in binary format |
| LOAD | Load a saved hive at a specified root/subkey |
| UNLOAD | Unload a previously loaded hive |
| RESTORE | Restore saved hive data |
| COMPARE | Compare keys/values |
| EXPORT | Export selected key to text .reg file |
| IMPORT | Apply .reg entries |
| FLAGS | Query or set registry key flags where supported |

Typical return code 0 success, 1 failure; COMPARE uses 0 identical, 1 failure, 2 differences. In CMD inspect echo %ERRORLEVEL%; PowerShell uses $LASTEXITCODE. A successful code confirms command execution, not necessarily the intended policy effect.

### Query switches

| Switch | Meaning |
|---|---|
| /v name | Query named value; with /f can limit search to value names |
| /ve | Query unnamed/default value |
| /s | Recurse through descendants |
| /se char | Specify one-character multi-string display separator |
| /f pattern | Search pattern |
| /k | Search key names only |
| /d | Search data only |
| /c | Case-sensitive search |
| /e | Exact match |
| /t type | Filter by registry type |
| /z | Verbose numeric type identifier |
| /reg:32 | Access 32-bit view |
| /reg:64 | Access 64-bit view |

Default search is case-insensitive and permits partial matches. Quote paths/data with spaces. Remote syntax \\Machine\HKLM or HKU is supported for applicable operations, subject to authorization, connectivity and Remote Registry configuration. No remote commands required. Avoid broad recursive registry searches when a precise path suffices.

Supplied help examples use a historical ResKit key (may not exist) for Version queries, remote Setup subkeys and multi-string separators. The following original equivalent examples scope to a harmless practice key:
~~~cmd
reg query "HKCU\Software\HTB-Academy"
reg query "HKCU\Software\HTB-Academy" /v CourseName
reg query "HKCU\Software\HTB-Academy" /s
reg query "HKCU\Software\HTB-Academy" /f "Windows Fundamentals" /d /t REG_SZ /c /e
reg query "HKCU\Software\HTB-Academy" /v LabComplete /z
reg query "HKCU\Software\HTB-Academy" /ve
~~~
The last query may report a missing default value; that is not a failure of the entire registry. Supplied examples also demonstrate searching binary data /f 0F /d /t REG_BINARY and HKLM /f SYSTEM /t REG_SZ /c /e; these are broad examples, not needed to answer the questions.

### Practice key — create, query, update, delete

Only use a fresh key created by you on an owned machine or disposable authorized lab. First check whether the intended key exists. If it does, choose a different unique name rather than overwriting existing data. Commands below follow the supplied practice key name and omit forced writes where possible.

~~~cmd
reg query "HKCU\Software\HTB-Academy"
reg add "HKCU\Software\HTB-Academy" /v CourseName /t REG_SZ /d "Windows Fundamentals"
reg add "HKCU\Software\HTB-Academy" /v LabComplete /t REG_DWORD /d 1
reg query "HKCU\Software\HTB-Academy"
~~~
Illustrative output:
~~~text
HKEY_CURRENT_USER\Software\HTB-Academy
    CourseName      REG_SZ       Windows Fundamentals
    LabComplete     REG_DWORD    0x1
~~~

/v value name, /t type, /d data, /f suppresses confirmation (use only after checking exact path; source uses /f). ADD can create a key and entry or update an existing value. The lesson creates CreatedBy and modifies only the harmless LabComplete flag:
~~~cmd
reg add "HKCU\Software\HTB-Academy" /v CreatedBy /t REG_SZ /d "reg.exe" /f
reg add "HKCU\Software\HTB-Academy" /v LabComplete /t REG_DWORD /d 0 /f
reg query "HKCU\Software\HTB-Academy"
~~~
Illustrative output: CourseName REG_SZ Windows Fundamentals; LabComplete REG_DWORD 0x0; CreatedBy REG_SZ reg.exe. This has no effect on Windows UAC.

Original backup example for the synthetic key:
~~~cmd
reg export "HKCU\Software\HTB-Academy" "%TEMP%\HTB-Academy-practice.reg"
~~~
Review exported text and protect it from disclosure; import only a known approved file, since import applies changes and does not necessarily remove later additions. Export is not a complete system backup.

Delete only the value or key created exclusively for practice. Review target and use confirmation instead of /f where feasible:
~~~cmd
reg delete "HKCU\Software\HTB-Academy" /v CreatedBy
reg delete "HKCU\Software\HTB-Academy"
~~~
The first deletes just CreatedBy; the second deletes the practice key and its descendants. The supplied lesson uses /f on both; no forced deletion is necessary here. Do not delete system keys.

### PowerShell equivalents

~~~powershell
Get-ItemProperty -LiteralPath 'HKCU:\Software\HTB-Academy'
Get-ItemPropertyValue -LiteralPath 'HKCU:\Software\HTB-Academy' -Name CourseName
Get-Acl -LiteralPath 'HKCU:\Software\HTB-Academy' | Format-List Owner,AccessToString
~~~
Registry provider exposes HKCU: and HKLM: drives. Other roots can use Registry::HKEY_USERS etc. LiteralPath avoids wildcard interpretation. No commands were run on a real Windows system in this lesson.

## Registry permissions and User Account Control

Registry keys have security descriptors and ACLs. Standard accounts may edit appropriate personal keys; system keys frequently require elevation. Access denied or elevation required can indicate missing permissions, but do not automatically elevate an unknown command. UAC helps control administrative elevation; administrative approval mode normally uses a filtered token and prompts when elevation is required. It is not a replacement for least privilege. UAC master policy path:
~~~text
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System
~~~
EnableLUA is REG_DWORD. 1 (0x1) enables Admin Approval Mode and related UAC policy behavior; 0 (0x0) disables it. Changing the setting generally needs administrative rights and restart before full effect. The homework asks for the query output after disabling it on the disposable assigned lab. The numeric answer is derivable without weakening a real machine. Read-only verification:
~~~cmd
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v EnableLUA
~~~
Example enabled output: EnableLUA REG_DWORD 0x1. Expected disabled-state output: EnableLUA REG_DWORD 0x0. These are illustrative, not observed. No actual policy write, elevated action, reboot or target connection was performed. Do not disable UAC on personal or production systems. If completing the actual state-change lab, follow its authorized instructions and reset the disposable target after use.

## Professional security application

Registry monitoring supports configuration baselines, change management and incident investigation. Compare approved software settings and security policies against expected state; an unexpected change is a lead, not proof of compromise. Windows Security auditing and endpoint monitoring require configuration. For hypothetical UniTrack/ProTrack-MX deployments, keep application settings scoped appropriately, avoid plaintext secrets in registry entries or exports, restrict write access, preserve backups and use approved change control. Windows Registry ACLs do not replace application authorization. No changes to either real project.

## References

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Predefined Registry keys](https://learn.microsoft.com/en-us/windows/win32/sysinfo/predefined-keys) · [Registry data types](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-value-types)
- [reg operations](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg) · [reg query](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg-query) · [reg add](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg-add) · [reg delete](https://learn.microsoft.com/windows-server/administration/windows-commands/reg-delete)
- [reg export](https://learn.microsoft.com/windows-server/administration/windows-commands/reg-export) · [reg import](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/reg-import)
- [UAC settings](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/settings-and-configuration) · [EnableLUA policy specification](https://learn.microsoft.com/openspecs/windows_protocols/ms-gpsb/958053ae-5397-4f96-977f-b7700ee461ec)
- [HTB free beginner learning](https://www.hackthebox.com/hacker/htb-for-beginners) · [Publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

### Question 1 (+20)
Use reg.exe to disable UAC on the target system. After modifying EnableLUA, what hexadecimal value is returned by reg query?

~~~text
0x0
~~~
Source: supplied Section 5 UAC explanation and query format; [Microsoft EnableLUA policy](https://learn.microsoft.com/openspecs/windows_protocols/ms-gpsb/958053ae-5397-4f96-977f-b7700ee461ec). Verification: expected value derived from documentation, not live retrieval or actual UAC modification. Acceptance pending.

### Question 2 (+20)
Which registry hive stores settings for the currently logged-on user? Format: AAAA_BBBBBBB_CCCC

~~~text
HKEY_CURRENT_USER
~~~
Source: supplied hive table; [Microsoft predefined keys](https://learn.microsoft.com/en-us/windows/win32/sysinfo/predefined-keys). Verification: confirmed from source, acceptance pending.

### Question 3 (+20)
What data type is used by the EnableLUA value?

~~~text
REG_DWORD
~~~
Source: supplied EnableLUA query output and policy description. Verification: directly confirmed; acceptance pending.

### Question 4 (+20)
What data type is used for storing multiple text strings in the Windows Registry?

~~~text
REG_MULTI_SZ
~~~
Source: supplied type table; [Microsoft value types](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-value-types). Verification: directly confirmed; acceptance pending.

All four answers documented for eligible free-course training. No target endpoint or password published. Next: submit answers, Mark Complete & Next, provide Section 6.

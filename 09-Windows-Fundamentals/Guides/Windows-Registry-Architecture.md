# Windows Registry architecture

[Lesson](../05-Windows-Registry.md) · [Predefined keys](https://learn.microsoft.com/en-us/windows/win32/sysinfo/predefined-keys) · [Value types](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-value-types)

Registry stores configuration for Windows, hardware, services, users and applications. Key/subkey containers hold named or unnamed values; values have type and data. Root HKLM = machine, HKCU = current user, HKU = loaded profiles, HKCR = merged class registration, HKCC = current hardware profile alias. Root keys are not always separate on-disk hives. HKCU commonly maps to loaded user SID; HKLM edits commonly require elevation, subject to ACL.

Types: REG_SZ text, REG_DWORD 32-bit number, REG_QWORD 64-bit number, REG_MULTI_SZ null-terminated string sequence, REG_BINARY bytes, REG_EXPAND_SZ expandable variables, REG_NONE undefined. Decimal 255 = 0xFF; 0=0x0; 1=0x1. DWORD stores four bytes. A value's meaning comes from its application. Some x64 keys expose separate registry views; query /reg:32 or /reg:64 where relevant.

Run regedit; hierarchy left, Name/Type/Data right, address bar path. Original synthetic example: HKCU\Software\HTB-Academy with CourseName REG_SZ Windows Fundamentals and LabComplete REG_DWORD 1. Use a new unique key if the name already exists. Never mistake a sample path for a required system key. Do not copy or edit security settings blindly. The offline simulator does not access Registry. Keep secrets out of exports and use approved changes and backups.

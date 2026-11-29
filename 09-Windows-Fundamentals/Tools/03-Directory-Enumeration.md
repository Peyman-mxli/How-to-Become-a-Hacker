# Directory enumeration: CMD and PowerShell

Built-in tools; no installation. [dir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir) · [tree](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tree) · [more](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/more) · [type](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/type) · [Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)

~~~cmd
dir C:\ /a
dir C:\ /ad /b
dir C:\ /a:h
dir C:\ /a:s
dir "C:\Program Files" /a
tree "C:\Program Files (x86)\VMware"
tree C:\ /f | more
tree C:\Academy /f /a
type C:\Academy\flag.txt
~~~

/a includes all attributes; /ad directories; /a:h hidden; /a:s system; /a:-d non-directories; /b bare names; /p pages; /o:n sorts; /s recursively lists. tree /f includes files and /a draws ASCII lines. more paginates; Space next screen, Enter next line, Q quit. Quote paths containing spaces. type reads text. <DIR> is a directory; <JUNCTION> is a reparse point. Dates, sizes, volume labels and serials are output metadata. Do not publish real serials. Whole-drive recursive listing can be slow; scope to the approved directory.

~~~powershell
Get-ChildItem -LiteralPath C:\ -Force
Get-ChildItem -LiteralPath C:\ -Directory -Force | Select-Object Name,Attributes
Get-Content -LiteralPath "C:\Academy\flag.txt"
~~~

PowerShell dir aliases Get-ChildItem; CMD switches are not interchangeable. -LiteralPath disables wildcard interpretation; -Force shows hidden/system items without bypassing access control. -Directory filters folders; the pipeline passes objects. Use cmd.exe /c "dir C:\ /a" to invoke CMD syntax. For access denied, respect scope; for path not found, confirm the assigned lab and spelling. No live commands run by the assistant.

[Back to lesson](../02-Operating-System-Structure.md)

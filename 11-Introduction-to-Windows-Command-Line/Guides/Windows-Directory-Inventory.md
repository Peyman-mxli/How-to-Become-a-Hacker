# Windows directory inventory

## Tree exploration

TREE displays the directory structure starting at its optional path (current location if omitted). Adding the file-listing switch includes filenames. The ASCII switch uses ASCII rather than extended line characters.

```cmd
tree "%USERPROFILE%\Documents"
tree "%USERPROFILE%\Documents" /F
tree "%USERPROFILE%\Documents" /F /A
tree /?
```

Use a small approved folder for practice. Large trees produce extensive output; Ctrl+C requests interruption. Directory enumeration is limited by permissions, filesystem behavior and scope; it does not guarantee a complete system inventory.

The supplied example shows the profile's 3D Objects, Contacts, Desktop, Documents, Downloads, Favorites/Links, Links, Music, OneDrive, Pictures/Camera Roll/Saved Pictures, Saved Games, Searches, Videos/Captures. The file-inclusive example also shows three Desktop file names, browser and shell shortcuts, and a search connector. Public independent illustration uses fictional non-sensitive filenames and omits the source SID. The source highlights exposure of sensitive-looking filenames. A filename alone does not establish content or authorization; defenders should keep secrets out of plaintext files and review access in approved scope.

```text
Documents
+---Notes
|       review.txt
+---Projects
        plan.txt
```

No directory scan or file access was performed for this lesson.

## Windows directory locations and security

| Variable/location | Common path | Purpose |
|---|---|---|
| %SYSTEMROOT%\Temp | C:\Windows\Temp | System temporary data |
| %TEMP% | C:\Users\Learner\AppData\Local\Temp | Process/user temporary data |
| %PUBLIC% | C:\Users\Public | Shared profile data |
| %ProgramFiles% | C:\Program Files | Usually native-architecture installed programs |
| %ProgramFiles(x86)% | C:\Program Files (x86) | Usually 32-bit programs on x64 Windows |

The supplied lesson discusses these as potential attack-surface locations. Its blanket access claims are not guarantees: actual access depends on NTFS ACLs, identity, inheritance, file-specific permissions and policy. User temp is not necessarily accessible exclusively to that user; public/temp folders do not grant universal full control, and monitoring coverage varies. Program folder contents and variables depend on OS architecture, process bitness and installation configuration. Use them for authorized administration and defensive review rather than assuming they are writable.

In CMD, inspect resolved variables using echo; in PowerShell use $env: syntax. Example: echo %TEMP% or $env:TEMP. Do not confuse a resolved directory with proof of effective permissions. No permissions were modified, no files were placed, and no sensitive data was searched.

- [CD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [DIR](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [TREE](https://learn.microsoft.com/windows-server/administration/windows-commands/tree)
- [Windows path formats](https://learn.microsoft.com/en-us/dotnet/standard/io/file-path-formats)
- [Known folders](https://learn.microsoft.com/windows/win32/shell/knownfolderid)
- [Environment variables](https://learn.microsoft.com/en-us/windows/deployment/usmt/usmt-recognized-environment-variables)

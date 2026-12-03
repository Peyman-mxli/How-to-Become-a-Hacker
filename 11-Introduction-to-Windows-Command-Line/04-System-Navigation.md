# 04 — System Navigation

December 2, 2026 | Independent learning notes

[Module index](README.md) · [Previous lesson](03-Getting-Help.md)

Objectives: list directories, identify the working directory, navigate absolute/relative paths, explore bounded directory trees, and understand common Windows folders.

## Navigation fundamentals

DIR without a path lists the current directory; DIR /? displays command usage. The source example from Desktop contains six files totaling 2,391 bytes (five empty files and one shortcut), two dot-directory entries, and 35,102,117,888 free bytes. This is supplied example output, not an executed exercise.

CD or CHDIR without arguments prints the working directory in CMD. A fully qualified drive path starts at a drive root. Relative paths resolve from the current location. A: and B: historically represented floppy drives; C: commonly represented the first hard drive and is often the Windows system drive, but other drives have independent roots and Windows need not be installed on C:.

The supplied relative example is inconsistent: from C:\htb, .\Pictures normally resolves to C:\htb\Pictures, not C:\Users\htb\Pictures. A consistent illustration follows.

```cmd
cd C:\Users\Learner
cd .\Pictures
cd
cd ..\..\..\
cd
```

Assuming the folders exist, the first CD sets the user folder on the current C: drive; the second selects Pictures; the three parent segments return to C:\. Dot means current directory, double dot means parent directory. Neither is a literal folder to create.

| Example | Meaning |
|---|---|
| cd | Display working directory |
| chdir | Same CMD command |
| cd .. | Move one level up |
| cd \ | Move to current drive root |
| cd "C:\Program Files" | Change location using a quoted path |
| cd /d D:\Training | Switch drive and directory if path exists |
| D: | Switch to drive D's current directory |
| dir "C:\Users\Learner" | List a specified directory without changing location |

A drive-relative path such as C:Notes is distinct from C:\Notes. In PowerShell use Get-Location (or pwd), Set-Location and Get-ChildItem; cd and dir are aliases and syntax differs. Commands are illustrative and not executed.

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

## Visual and interactive references

![Eight original framed panels](Assets/04-System-Navigation.svg)

- [Path navigation guide](Guides/Windows-Path-Navigation.md)
- [Directory inventory and locations](Guides/Windows-Directory-Inventory.md)
- [Command reference](Tools/04-System-Navigation-Commands.md)
- [Three offline views](Assets/04-System-Navigation-Interactive.html) — open locally; browser behavior not independently tested.

## References

- [CD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [DIR](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [TREE](https://learn.microsoft.com/windows-server/administration/windows-commands/tree)
- [Windows path formats](https://learn.microsoft.com/en-us/dotnet/standard/io/file-path-formats)
- [Known folders](https://learn.microsoft.com/windows/win32/shell/knownfolderid)
- [Environment variables](https://learn.microsoft.com/en-us/windows/deployment/usmt/usmt-recognized-environment-variables)

## Questions and Answers

Two mandatory questions (+30 displayed XP each); source-supported responses supplied privately. Section also displays +15 XP. No target spawned in supplied interface; no live SSH or command execution for this lesson. Platform acceptance and earned XP unverified. Public notes omit copied assessment prompts/solutions and lab credentials because publication eligibility is unverified.

Previous Section 3 follow-up: learner's PowerShell screenshot showed missing-space DOSKEY invocation producing CommandNotFoundException, followed by syntactically correct invocation returning no history. PowerShell has its own history; switching to interactive CMD was suggested but successful CMD history output was not supplied. Prior SSH timeout remains unresolved.

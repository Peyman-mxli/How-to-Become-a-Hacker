# Windows path navigation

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

- [CD](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [DIR](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [TREE](https://learn.microsoft.com/windows-server/administration/windows-commands/tree)
- [Windows path formats](https://learn.microsoft.com/en-us/dotnet/standard/io/file-path-formats)
- [Known folders](https://learn.microsoft.com/windows/win32/shell/knownfolderid)
- [Environment variables](https://learn.microsoft.com/en-us/windows/deployment/usmt/usmt-recognized-environment-variables)

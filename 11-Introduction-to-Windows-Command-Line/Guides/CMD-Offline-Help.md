# CMD offline help

[Section 3](../03-Getting-Help.md)

## Finding commands and reading syntax

In an actual CMD session:

```cmd
help
help time
help ipconfig
ipconfig /?
```

The first command lists supported commands with brief descriptions. The help catalogue includes external utilities as well as interpreter commands; membership does not prove a command is a CMD built-in. The example in the lesson lists ASSOC (file extension associations), ATTRIB (file attributes), BREAK (legacy Ctrl+C checking), BCDEDIT (boot configuration), CACLS (legacy file ACL management), CALL (invoke a batch program), CD and CHDIR (current directory), CHCP (active code page), and CHKDSK (disk checking). Reading documentation is not authorization to change configuration. CACLS is deprecated; use current supported documentation for administration.

`help time` explains display and setting of system time. Syntax: `TIME [/T | time]`. Square brackets mark an optional choice; the vertical bar within syntax documentation separates alternatives, not a pipeline to type. Bare TIME may prompt for a new time; Enter retains the current value. With command extensions enabled, `time /t` displays the time without prompting. Do not change system time merely to practice.

The lesson's `help ipconfig` example reports that the utility is unsupported by HELP and suggests the executable's own usage switch. Not all external commands or third-party programs implement the same help convention. Consult trusted documentation when the program has no built-in help.

In PowerShell, HELP is different: use Get-Help for cmdlets, or enter cmd.exe to practice actual CMD syntax. Linux/WSL has manual pages (for example `man ls`, when installed), and many external commands provide --help. PowerShell and Linux examples here are supplementary comparisons, not separate HTB exercises.

## Offline learning scenario

The course describes an authorized internal GreenHorn engagement where external network access and personal reference devices are unavailable. Local help enables syntax discovery without Internet access. It is also useful for ordinary offline administration, version-specific options and avoiding errors. Do not treat a restricted network as permission to bypass the restrictions. Online references include Microsoft documentation and SS64; local help remains the primary fallback.

- [Microsoft Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
- [HELP](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/help)
- [TIME](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/time)
- [IPCONFIG](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
- [DOSKEY](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/doskey)
- [CLS](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cls)
- [SS64 CMD reference](https://ss64.com/nt/)
- [Linux manual reader](https://man7.org/linux/man-pages/man1/man.1.html)

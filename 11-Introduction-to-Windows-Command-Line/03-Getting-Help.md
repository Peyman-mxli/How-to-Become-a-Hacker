# 03 — Getting Help

December 2, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](02-Command-Prompt-Basics.md)

Learning goals: discover CMD commands, read offline syntax, locate online references, use screen clearing and session history, and safely interrupt foreground operations.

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

## Screen clearing and history

```cmd
cls
doskey /history
```

CLS clears visible console output, not the executed-command history, and is not a secure deletion or audit-log removal operation. DOSKEY reports the current interactive command history. It generally does not persist across new CMD sessions by default; console host and remote terminal behavior may differ.

| Key or command | Traditional CMD console behavior |
|---|---|
| DOSKEY history option | Display recorded commands |
| Page Up | Recall earliest entry |
| Page Down | Recall latest entry |
| Up arrow | Recall earlier commands |
| Down arrow | Recall newer commands |
| Right arrow | Recall one character from matching prior command when appropriate; otherwise cursor movement |
| Left arrow | Cursor movement; lesson does not assign a special history action |
| F3 | Recall previous command/remainder |
| F5 | Cycle backward through history |
| F7 | Interactive history selection |
| F9 | Recall an entry by its history number |

Function-key behavior is host-dependent (classic console, Windows Terminal, SSH or keyboard settings). Recall is not the same as executing. Review recalled commands before Enter, especially if they alter state.

The lesson history illustrates repeated systeminfo, ipconfig /all, cls, help, history queries and ping. Displayed history consists of commands, not their prior output. Linux-style history is not a standard CMD command. To preserve a reviewed record locally:

```cmd
doskey /history > command-history.txt
```

The redirection creates or overwrites a file in the current directory; use an approved private destination and review sensitive strings before sharing. This export is optional and was not performed. Avoid recording passwords/tokens on command lines. Neither CLS nor history deletion guarantees removal of other logs.

## Interrupting a running command

Ctrl+C requests interruption of the foreground console operation. It does not guarantee forceful termination of every program, child process or service. The application can handle or ignore interruption; interrupted writes may leave partial results. CMD's exit command is different: it closes the shell session.

The lesson ping example reports two replies (22 and 25 ms), two packets sent and received, zero loss, min 22/max 25/average 23 ms before interruption. Those are historical supplied sample values, not a new network test. For optional local practice, use loopback rather than an external destination:

```cmd
ping -t 127.0.0.1
```

Press Ctrl+C to request termination. No ping was performed for this section.

## Previous-section practical follow-up

The learner's local PowerShell screenshot shows that the initial where invocation produced no executable path, while where.exe located C:\Windows\System32\cmd.exe. This confirms the expected interpreter location on the learner's local Windows installation, not the remote lab. A subsequent SSH attempt to the assigned Academy target timed out on TCP 22 before authentication. Root cause remains unknown. A TCP connectivity check was suggested but no result was supplied. Do not claim that the VPN is disconnected or the target expired without evidence. No new connection is necessary to locate answers in this lesson.

## Visual references

![Six original visual panels](Assets/03-CMD-Help.svg)

- [Offline help guide](Guides/CMD-Offline-Help.md)
- [Console history and interruption](Guides/CMD-History-and-Interruption.md)
- [Command reference](Tools/03-CMD-Help-Commands.md)
- [Two offline learning views](Assets/03-CMD-Help-Interactive.html) — open locally; browser behavior not independently tested.

## References

- [Microsoft Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
- [HELP](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/help)
- [TIME](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/time)
- [IPCONFIG](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
- [DOSKEY](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/doskey)
- [CLS](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cls)
- [SS64 CMD reference](https://ss64.com/nt/)
- [Linux manual reader](https://man7.org/linux/man-pages/man1/man.1.html)

## Questions and Answers

Three mandatory questions, each worth 30 displayed XP. All three source-supported answers were provided privately. Platform acceptance and earned rewards remain unverified. Public documentation is an independent conceptual reference rather than a copied assessment sheet; access-tier publication eligibility remains unverified. No target credentials or temporary addresses are included. No required installation or live command execution was completed for Section 3.
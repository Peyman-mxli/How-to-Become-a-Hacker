# CMD history and interruption

[Section 3](../03-Getting-Help.md)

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

- [Microsoft Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
- [HELP](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/help)
- [TIME](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/time)
- [IPCONFIG](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
- [DOSKEY](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/doskey)
- [CLS](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cls)
- [SS64 CMD reference](https://ss64.com/nt/)
- [Linux manual reader](https://man7.org/linux/man-pages/man1/man.1.html)

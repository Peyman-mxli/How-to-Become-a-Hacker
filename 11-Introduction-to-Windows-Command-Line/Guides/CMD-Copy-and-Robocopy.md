# Copy and Robocopy

## Robocopy: safe copy, metadata and preview

Robocopy works with directory sources/destinations and optional file patterns. A plain invocation does not recursively copy subdirectories by default. It can copy data, attributes, timestamps and optionally security information; default /COPY:DAT preserves data, attributes and timestamps, not ownership or ACLs. /DCOPY:DA is the directory default shown in the supplied example. /COPYALL requests DATSOU, subject to authorization/rights. It is not a guaranteed forensic acquisition tool.

| Option | Meaning |
|---|---|
| /S | Nonempty subdirectories |
| /E | Include empty subdirectories |
| /L | Preview/list without performing copy/deletion |
| /B | Backup mode, requires relevant privileges |
| /ZB | Restartable mode with backup-mode fallback |
| /MIR | Mirror directory tree, includes /E and /PURGE |
| /A-:SH | Clear system/hidden attributes on copied files |
| /R:2 | Retry failed copies twice |
| /W:2 | Wait two seconds between retries |
| /COPY:DAT | Data, attributes, timestamps |
| /MOV, /MOVE | Move files, or files and directories; removes source after copy |

The supplied basic report shows seven files copied, zero failed, three extra destination directories and 38.1 k bytes, with /R:1000000 /W:30 defaults. The destination DIR shows six visible files because the hidden/system desktop.ini can be omitted from a normal listing. The later backup-mode example reports missing backup/restore user rights, plus other diagnostic text; no permission bypass is established. The mirror example copies two files totaling 29 bytes and has no extra destination entries. It uses a different source and destination, so it does not demonstrate that /MIR overcomes the failed backup permission check.

Critical correction: /MIR does not grant privileges or defeat access control; it deletes destination-only items to align destination with source. It does not inherently mark all copied files hidden/system. /A-:SH explicitly changes attributes and is not necessary for ordinary copies. Avoid these options unless approved and their consequences are understood. Preview with /L, choose an empty dedicated destination for backups, and avoid real production paths in practice.

```cmd
robocopy Source Destination\RoboSample /E /L /R:2 /W:2
robocopy Source Destination\RoboSample /E /R:2 /W:2
echo %ERRORLEVEL%
tree Destination\RoboSample /F
robocopy Source Destination\RoboSample example.txt /L
```

Read the report: Total, Copied, Skipped, Mismatch, FAILED and Extras. Robocopy exit codes 0–7 are nonfatal result combinations (including copies, extras and mismatches); 8 or higher indicates at least one copy failure. Review results; do not equate nonzero with failure. Capture the exit code immediately. For evidence preservation use authorized processes, hashes and appropriate metadata options; ordinary copying can change timestamps or other state. No live copy or mirror was performed in this lesson.

- [Microsoft cmd](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd)
- [Microsoft mkdir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/mkdir)
- [Microsoft rmdir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/rmdir)
- [Microsoft move](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/move)
- [Microsoft xcopy](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/xcopy)
- [Microsoft robocopy](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/robocopy)
- [Microsoft more](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/more)
- [Microsoft openfiles](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/openfiles)
- [Microsoft type](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/type)
- [Microsoft echo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/echo)
- [Microsoft fsutil-file](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-file)
- [Microsoft ren](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ren)
- [Microsoft replace](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/replace)
- [Microsoft find](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/find)
- [Microsoft del](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/del)
- [Microsoft attrib](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/attrib)
- [Microsoft copy](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/copy)

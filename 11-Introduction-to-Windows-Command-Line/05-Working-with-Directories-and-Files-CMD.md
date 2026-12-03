# 05 — Working with Directories and Files - CMD

December 3, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](04-System-Navigation.md)

## Directory operations

A directory organizes nested files and directories. The lesson's hotel analogy maps drive/root to a hotel, directory levels to floors and hallways, and files to rooms. CD/CHDIR shows or changes location, DIR lists entries and TREE /F shows directory structure with files.

Use an isolated disposable training folder, not a project, profile root or system directory. These examples assume an interactive CMD session and that the folder HTB-CLI-S05 does not already exist. Check first; if it exists choose a fresh name.

```cmd
cd /d "%TEMP%"
dir /a
mkdir HTB-CLI-S05
cd HTB-CLI-S05
md Source
mkdir Destination
mkdir Source\Empty
echo Sample training note>Source\example.txt
dir
tree /F
```

MD and MKDIR are equivalent CMD built-ins, not separate programs. With extensions enabled intermediate directories can be created. Quotes protect names containing spaces.

RD and RMDIR are equivalent. Without switches they remove an empty directory. The supplied lesson's first removal fails because the folder contains entries; /S requests recursive removal, normally with confirmation. /Q suppresses confirmation when used with /S. These operations normally bypass the Recycle Bin. Do not apply them to real Git projects, profile directories or unreviewed paths. An example for an empty, explicitly created directory only:

```cmd
mkdir EmptyPractice
rd EmptyPractice
dir
```

The lesson demonstrates folder creation twice (five files/353 bytes unchanged, displayed directory count rises from five to six to seven) and a subsequent recursive removal (count drops to six). Free-space changes are not attributable solely to these actions.

MOVE transfers a file or directory and can rename it. COPY duplicates a file, leaving the source. In the supplied example the source tree has six files and one subdirectory, then one directory is moved to Documents; a destination listing verifies presence but a full verification also checks source absence and expected contents. Directory moves may fail across volumes; permissions, locks and collisions matter.

```cmd
mkdir MovePractice
echo temporary>MovePractice\item.txt
move MovePractice Destination\MovePractice
tree Destination /F
dir /a
```

XCOPY copies directory contents rather than necessarily recreating the outer source folder. /S includes nonempty subdirectories; /E includes empty subdirectories, /I treats ambiguous destination as directory, /K retains read-only attribute, /H includes hidden/system files. It is still documented and available; Robocopy is usually more capable. XCOPY cannot generally bypass ACLs or exclusive file sharing locks. /K is not a complete metadata-preservation guarantee.

```cmd
xcopy Source Destination\XcopySample /S /E /I /K
tree Destination\XcopySample /F
```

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

## Text viewing, creation and redirection

MORE pages long text; Space advances a page, Enter a line, Q quits. /S collapses repeated blank lines in display, not in the source file. The lesson's first view reaches 6%, the compressed display reaches 27%; these percentages are sample values, not guarantees. Piping IPCONFIG /ALL to MORE paginates network configuration (hostname, adapter description, DHCP, addresses, etc.). Avoid exposing private configuration in public documentation.

```cmd
more Source\example.txt
more /S Source\example.txt
ipconfig /all | more
type Source\example.txt
type Source\example.txt > copied-text.txt
type Source\example.txt >> copied-text.txt
```

TYPE displays text files and can redirect output via CMD operators. The supplied lesson shows a biography with encoding artifacts, then appending one file to another; use fictional content rather than reproducing credential-like sample strings. TYPE is not guaranteed to avoid sharing conflicts; do not assume it is a binary viewer. OPENFILES queries opened/shared files with appropriate permissions; local tracking is off by default and enabling it may require reboot and incur overhead. Disconnecting open files can disrupt users. Read help only unless authorized.

```cmd
openfiles /?
echo First training line>demo.txt
echo Second training line>>demo.txt
type demo.txt
ren demo.txt superdemo.txt
dir
```

ECHO prints text; > creates or overwrites, >> appends. REN and RENAME are equivalent; rename changes the name within the same directory, not the path. FSUTIL FILE CREATENEW creates a specified-size zero-filled file (example size 222 bytes); it may require administrative privileges. Overwriting with ECHO changes its size, as the lesson illustrates. REPLACE updates matching files at a destination and has options; review replace /? rather than overwriting valuable data.

```cmd
fsutil file /?
replace /?
```

## Input/output and conditional execution

| Operator | CMD behavior |
|---|---|
| > | Redirect stdout to file; create/truncate |
| >> | Append stdout |
| < | Read stdin from file |
| pipe (vertical bar) | Send stdout to next command's stdin |
| & | Run next command regardless of prior result |
| && | Run next command if prior succeeds |
| double pipe | Run next command if prior fails |
| 2> | Redirect stderr (supplemental) |

```cmd
echo a b c d e>test.txt
echo f g h i j k see how this works now?>>test.txt
type test.txt
find /i "see" < test.txt
ipconfig /all | find /i "IPv4"
echo First & echo Second
cd Source && echo Directory exists
cd NonexistentTrainingFolder || echo Directory unavailable
```

In the lesson, redirected IPCONFIG creates a 1,813-byte file and raises visible file total from 211 to 2,024 bytes. FIND /I is case-insensitive; input redirection searches the supplied text. The pipe example filters IPv4 lines, not necessarily a complete address inventory. The chained ping example runs the second command regardless of ping result; four sample replies and timings are historical, not a fresh test. The conditional CD example writes only after successful navigation. CMD single quotes are normally literal. PowerShell 5.1 has different syntax: < is not supported as CMD input redirection, & is invocation, && and double-pipe chain operators require modern PowerShell. Use an actual CMD session for these examples.

## Deleting, copying and moving files

DEL and ERASE are equivalent built-ins for files. They accept exact names, lists and wildcards. Supplying a directory name can remove its contents, not the directory itself. Preview matching files with DIR before deletion. Prefer exact paths and /P (per-file confirmation). Deletion normally bypasses Recycle Bin.

| DEL option | Effect |
|---|---|
| /P | Confirm each deletion |
| /F | Force deletion of read-only files, not bypass ACL |
| /S | Search subdirectories for matches |
| /Q | Quiet mode for wildcard confirmation |
| /A | Select files by attributes |

Attribute letters: R read-only; H hidden; S system; A archive; I not content indexed; L reparse point; O offline; minus prefix negates an attribute. DIR /A:R and DIR /A:H show read-only and hidden entries respectively. Attribute selection is not the same as permission elevation or forcing deletion. Hidden is not encryption. The lesson's seven five-byte files become six after deleting one, four after deleting two, then three after the read-only deletion; a separate hidden entry is found and removed. Exact wildcard removal examples from the source are not necessary for this exercise. Review scope and use a named disposable file only.

```cmd
echo disposable>delete-me.txt
dir delete-me.txt
del /p delete-me.txt
dir /a
```

COPY duplicates and may rename at destination; /V requests verification of writing, not a cryptographic comparison. MOVE removes the original when successful. Example source lesson shows one 2,418-byte file duplicated under a different name and a 27,648-byte executable copied with /V, then a 1,140-byte biography moved. No executable or real sensitive file is needed for practice.

```cmd
copy /v Source\example.txt Destination\copy-example.txt
move Destination\copy-example.txt Destination\moved-example.txt
dir Source
dir Destination
```

Inspect source and destination; compare hashes with certutil -hashfile or PowerShell Get-FileHash if integrity matters. Do not use overwrite suppression, wildcard deletion, or recursive removal on real data. No file operations were executed by the assistant; these are optional examples.

## Visual and interactive references

![Ten original panels](Assets/05-CMD-Files-and-Directories.svg)

- [Directory operations](Guides/CMD-Directory-Operations.md)
- [Copy and Robocopy](Guides/CMD-Copy-and-Robocopy.md)
- [Text I/O and file lifecycle](Guides/CMD-File-IO-and-Lifecycle.md)
- [Command reference](Tools/05-CMD-File-Commands.md)
- [Four offline views](Assets/05-CMD-Files-Interactive.html) — browser behavior not independently tested.

## References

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

## Questions and Answers

Two mandatory questions (+30 each), source-supported responses supplied privately; +15 section reward shown. No target spawned, no commands executed, no acceptance or earned XP confirmed. Independent notes omit copied assessment sheet, live credentials and source credential-like strings; publication eligibility remains unverified.

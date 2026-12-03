# Text I/O and file lifecycle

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

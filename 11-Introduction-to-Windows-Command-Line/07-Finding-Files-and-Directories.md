# 07 — Finding Files and Directories

December 8, 2026 | Independent study notes

[Module index](README.md) · [Previous lesson](06-Gathering-System-Information.md)

## Searching by name and content

The section follows navigation and file operations. WHERE searches filenames, FIND searches literal text, and FINDSTR searches patterns within text. Use an approved training host or a disposable folder on your own machine.

WHERE by default searches the current directory and PATH. If no extension is specified, PATHEXT can extend the search. The source locates calc.exe in System32; bio.txt is not found in the default scope but a recursive search of the student profile finds it in Downloads. The CSV wildcard example finds live-hosts.csv under AppData\Local. These are supplied historical examples, not actual measurements on the current lab. A no-match result does not establish absence elsewhere, and permissions may limit traversal.

```cmd
where calc.exe
where /r "%USERPROFILE%" bio.txt
where /r "%USERPROFILE%" *.csv
where /?
```

/R selects the starting directory and its subdirectories. /F quotes output paths, /T shows size and timestamps, /Q suppresses normal results and uses exit status. Filename wildcards * and ? match variable portions of filenames; they are distinct from regular-expression operators. Quote paths with spaces. PowerShell's where is normally Where-Object; use where.exe to invoke the Windows executable. For directories themselves, DIR /A:D with an appropriately scoped path is useful.

FIND matches literal strings in text files or stdin; it does not interpret regex. The source uses a literal word, then /N /I /V to show numbered nonmatching lines regardless of case. Supplemental /C counts matching lines. Use non-sensitive practice text.

```cmd
find "Windows" notes.txt
find /N /I /V "IP Address" example.txt
find /C /I "Windows" notes.txt
type notes.txt | find /I "Windows"
```

FINDSTR supports a limited regular-expression dialect, not full PCRE or PowerShell/.NET regex. The supplied lesson shows only the command name; the following independent examples and options extend it. Place switches before search expressions and filenames.

```cmd
findstr /?
findstr /R /N "^ID[0-9][0-9]$" notes.txt
findstr /I /L /C:"Windows training" notes.txt
findstr /R /N "^[0-9][0-9]*$" notes.txt
```

Options: /R regex (default), /L literal, /I case-insensitive, /N line numbers, /V nonmatching lines, /S recurse, /M filenames only, /B beginning, /E end, /X exact line, /C:"phrase" keeps the phrase together. Regex symbols include . (one character), * (zero or more of previous atom), ^ and $ (line boundaries), [class], [^class], [x-y], and backslash escaping. .* differs from the filename wildcard *. The example ^ID[0-9][0-9]$ matches exactly ID followed by two digits, subject to encoding and tool behavior. FINDSTR has encoding/line-length limitations; check the input format. FINDSTR and FIND are not identical to Linux grep. No sensitive files searched or read in this documentation step.

## Comparing files

COMP compares bytes of two files (or corresponding sets), normally expects equal sizes unless a partial line comparison is selected, and reports mismatch offsets. /D displays decimal byte values (default), /A character values, /L line numbers, /N=number limits comparison to the first specified lines, /C ignores letter case. The supplied examples report matching files, then character a versus b at offset 2 after changing one file. The mixed PowerShell example may use UTF-16LE redirection in Windows PowerShell 5.1, making a BOM relevant to that offset. Exact offsets depend on encoding and file contents. COMP may prompt for another comparison and stops after a limited number of mismatches; do not treat a partial comparison as proof of complete integrity.

```cmd
comp file-1.md file-2.md
comp file-1.md file-2.md /A
comp /?
```

FC displays text differences or compares binary bytes. It can resynchronize text after inserted/deleted lines. The lesson shows a blank line insertion and an added sentence, with shifted line numbers. The original credential-like sample strings are replaced with fictional training content.

| FC option | Meaning |
|---|---|
| /A | Shorten text difference blocks to first/last lines |
| /B | Binary comparison |
| /C | Ignore case |
| /L | ASCII text comparison |
| /LBn | Set line buffer size |
| /N | Display line numbers |
| /OFFLINE | Include offline-attribute files |
| /T | Do not expand tabs |
| /U | Unicode text comparison |
| /W | Normalize whitespace for comparison |
| /nnnn | Matching consecutive lines required for resynchronization |

```cmd
fc /N file-1.md file-2.md
fc /B file-1.md file-2.md
fc.exe /?
```

FC's /A differs from COMP's /A. FC exit codes: 0 identical under selected comparison mode, 1 different, 2 error. Text-mode flags can intentionally ignore differences; use binary comparison or cryptographic hashes when exact byte identity matters. In PowerShell, fc is an alias for Format-Custom; invoke fc.exe explicitly. Supplemental native hash command: Get-FileHash -Algorithm SHA256 file-1.md.

## Sorting datasets

SORT reads lines from a file, console, or pipe and outputs sorted lines. The supplied nine-letter dataset a,b,d,h,w,a,q,h,g becomes a,a,b,d,g,h,h,q,w. With /UNIQUE it becomes a,b,d,g,h,q,w (seven entries). /O specifies output file, /R reverses sort order, /+N selects the starting character for comparisons. /UNIQUE is shown in the course and documented in some Microsoft Learn locales; confirm local support with help or a disposable sample. Sort order is locale-dependent and is lexical rather than automatically numeric. Sorting can change meaningful order and removing duplicates can discard evidence; preserve originals and compare derived copies only when order does not matter.

```cmd
sort.exe file-1.md /O sort-1.md
sort.exe sort-1.md /UNIQUE
sort.exe /R file-1.md
type file-1.md | sort.exe
```

PowerShell sort is commonly an alias for Sort-Object. Use sort.exe for CMD-style syntax; native PowerShell example: Get-Content file-1.md | Sort-Object -Unique.

## Optional independent practice (not executed)

Create a new empty, disposable training folder first; do not reuse existing project files. In CMD:
```cmd
echo ID12>notes.txt
echo Windows training>>notes.txt
echo ID34>>notes.txt
findstr /R /N "^ID[0-9][0-9]$" notes.txt
copy notes.txt copy.txt
fc /B notes.txt copy.txt
echo Extra line>>copy.txt
fc /N notes.txt copy.txt
sort.exe notes.txt /O sorted.txt
type sorted.txt
```

The first search should match lines 1 and 3, binary comparison should initially match, then the added line should produce a text difference. Output is illustrative, not a verified execution.

## Assessment and practical status

Two mandatory questions (+30 XP each). Both answers located; the second practically verified. See practical verification below. Platform submission and accepted answer format pending.

## Learning aids

![Eight original panels](Assets/07-CMD-Search-and-Compare.svg)

- [Search guide](Guides/CMD-File-and-Text-Search.md)
- [Comparison and sorting guide](Guides/CMD-Comparison-and-Sorting.md)
- [Command reference](Tools/07-CMD-Search-Commands.md)
- [Four offline interactive views](Assets/07-CMD-Search-Interactive.html) — browser behavior not independently tested.

## References

- [Microsoft where](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/where)
- [Microsoft find](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/find)
- [Microsoft findstr](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/findstr)
- [Microsoft comp](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/comp)
- [Microsoft fc](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fc)
- [Microsoft sort](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sort)
- [Microsoft dir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)

## Practical verification — December 8, 2026

The learner remained authenticated to the assigned Windows training host. The required file was found and read using the existing SSH session; the exact flag, its decoded plaintext, the private target endpoint and the precise assessment-specific file location are retained privately.

| Stage | Observed result | Interpretation |
|---|---|---|
| Nested PowerShell | New PowerShell startup banner | Running powershell inside PowerShell starts another shell |
| WHERE alias | ParameterBindingException from Where-Object | PowerShell resolves where as an alias rather than the Windows search executable |
| CMD transition | Windows version banner and remote CMD prompt | Successful switch to Command Prompt |
| FIND sample | File not found | The illustrative notes.txt was not present in the working directory; it was not a failed text match |
| Recursive file search | One matching path returned under an authorized user-profile hierarchy | Assigned file located |
| TYPE with quoted full path | Base64-encoded text returned | Assigned file read successfully |

Reusable examples (substitute authorized filenames and paths):
```powershell
where.exe /R C:\Users example.txt
cmd.exe
```
```cmd
where.exe /R C:\Users example.txt
type "<returned-path>"
```

The observed flag was independently decoded successfully. Base64 is reversible encoding, not encryption. For independent practice, a synthetic example in PowerShell is:
```powershell
[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('SGVsbG8='))
```
Expected output: Hello. This sample command was not executed on the remote target. The actual decoding was checked separately with Python's standard base64 library.

Both mandatory responses are now located, the second verified from the learner's terminal output. The file contains encoded text; whether the platform expects the encoded value or decoded text has not yet been confirmed. Submit the observed file contents first, as the question requests the flag in the file. Platform acceptance and earned XP remain pending. No remote files were modified during the required search/read exercise. Next lesson: Section 8, Environment Variables.

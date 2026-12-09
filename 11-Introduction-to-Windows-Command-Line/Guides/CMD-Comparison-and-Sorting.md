# CMD comparison and sorting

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

- [Microsoft where](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/where)
- [Microsoft find](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/find)
- [Microsoft findstr](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/findstr)
- [Microsoft comp](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/comp)
- [Microsoft fc](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fc)
- [Microsoft sort](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sort)
- [Microsoft dir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)

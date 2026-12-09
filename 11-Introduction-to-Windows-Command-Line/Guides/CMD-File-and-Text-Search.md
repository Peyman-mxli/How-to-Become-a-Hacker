# CMD file and text search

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

- [Microsoft where](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/where)
- [Microsoft find](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/find)
- [Microsoft findstr](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/findstr)
- [Microsoft comp](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/comp)
- [Microsoft fc](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fc)
- [Microsoft sort](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sort)
- [Microsoft dir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)

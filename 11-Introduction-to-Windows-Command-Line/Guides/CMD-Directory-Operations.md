# Directory operations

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

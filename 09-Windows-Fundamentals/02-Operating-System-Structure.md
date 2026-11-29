# 02 — Operating System Structure

Module 09 | Section 2/15 | November 29, 2026 | One required +20 question; acceptance pending.

[Module index](README.md) · [Section 1](01-Introduction-to-Windows.md) · [Directory reference](Guides/Windows-Directory-Structure.md) · [CMD and PowerShell guide](Tools/03-Directory-Enumeration.md) · [Offline explorer](Assets/02-Directory-Interactive.html)

**Mandatory answer first:** c8fe8d977d3a0c655ed7cf81e4d13c75 — corroborated by several published walkthroughs; no live retrieval or submission confirmation. Lab-specific path: C:\Academy\flag.txt.

## Root, volumes and paths

Windows conventionally uses a drive-letter root such as C:\. Other letters can represent physical or virtual volumes, removable disks or mapped network shares. One physical SSD can contain multiple volumes. The C volume root is not itself a partition; on modern UEFI installations the EFI system partition contains boot files and is distinct from the OS volume. Windows drive paths differ from Linux's unified / root. C:\Users is absolute; C:Users is drive-relative. UNC paths begin with two backslashes and identify network resources.

![Eight original framed panels](Assets/02-Directory-Structure.svg)

## Standard directory structure

| Directory | Function and security context |
|---|---|
| C:\PerfLogs | Performance logs; may be empty. Do not assume logs always exist. |
| C:\Program Files | Typically native applications on x64 Windows; commonly 32-bit applications on 32-bit Windows. Install paths can be customized. |
| C:\Program Files (x86) | Typically 32-bit applications on x64 Windows. Native 16-bit programs generally do not run on x64 Windows without emulation. |
| C:\ProgramData | Often hidden; shared machine-wide application settings, caches and data. Access depends on ACLs. |
| C:\Users | User profiles, including Default and Public. |
| C:\Users\Default | Template for newly created profiles; not a regular shared account. |
| C:\Users\Public | Shared local files; network sharing depends on sharing configuration and permissions, not universally enabled. |
| C:\Users\<user>\AppData | Normally hidden per-user settings and data. |
| AppData\Roaming | Settings intended to follow roaming profiles where configured; not automatically synchronized on all systems. |
| AppData\Local | Machine-local settings and cache. |
| AppData\LocalLow | Data for applications operating with lower integrity levels; not a general sandbox or a secrecy guarantee. |
| C:\Windows | OS files. |
| C:\Windows\System | Historical compatibility directory; not necessarily present on every modern installation. |
| C:\Windows\System32 | Native system programs and DLLs; on x64 Windows primarily 64-bit. |
| C:\Windows\SysWOW64 | 32-bit system binaries on x64 Windows, despite name. |
| C:\Windows\WinSxS | Component store for servicing, repair, updates and optional features; hard links can inflate apparent size. Never manually delete. |

DLL = Dynamic Link Library, reusable compiled code loaded by a program. The supplied lesson simplifies search behavior: actual DLL resolution depends on application type, KnownDLLs, manifests, loaded modules, SafeDllSearchMode, explicit paths and loader flags. Use trusted libraries, secure installation directories and appropriate permissions; do not infer a vulnerability merely from a directory's presence. WOW64 redirects many 32-bit System32 requests to SysWOW64. The Sysnative virtual alias allows a 32-bit process to access the native system directory where supported.

## User profiles and environment variables

Example user Alex (synthetic): C:\Users\Alex\AppData\Roaming\ExampleApp holds preferences; Local contains caches, and LocalLow may hold low-integrity application data. ProgramData is machine-wide, not automatically writable by everyone. Hidden attributes reduce visibility but do not enforce authorization. Access control lists (ACLs) determine access. Never publish real browser data, tokens, student information or personal files.

~~~cmd
echo %SystemDrive%
echo %SystemRoot%
echo %USERPROFILE%
echo %APPDATA%
echo %LOCALAPPDATA%
echo %ProgramData%
~~~

~~~powershell
$env:SystemDrive
$env:SystemRoot
$env:USERPROFILE
$env:APPDATA
$env:LOCALAPPDATA
$env:ProgramData
~~~

## Command Prompt enumeration

~~~cmd
dir C:\ /a
~~~

dir lists files and folders; /a includes items with hidden and system attributes. Directory listing headers show volume label and serial, path, dates, times, sizes, entry type and final totals/free space. Do not publish actual serials. <DIR> indicates a directory; <JUNCTION> indicates a directory reparse point, often used for compatibility. Documents and Settings points to Users in the lesson's historical example; avoid assuming a junction is a separate physical copy. A normal-looking directory name is not proof of safety.

Historical listing interpretation: $Recycle.Bin stores recycled files; $WinREAgent relates to Windows recovery/update operations; AMTAG.BIN and RHDSetup.log are example-specific files, not universal; DumpStack.log and DumpStack.log.tmp relate to diagnostic dump stack activity; hiberfil.sys stores hibernation state; pagefile.sys backs committed virtual memory; swapfile.sys supports Windows memory management; Recovery contains recovery resources; System Volume Information contains protected volume metadata and restore-related data. Do not remove or open protected files unnecessarily. The historical 2020 dates/sizes are not measurements of the current lab.

~~~cmd
dir C:\ /ad
dir C:\ /a:h
dir C:\ /a:s
dir C:\ /ad /b
dir "C:\Program Files" /a
~~~

/ad selects directories, /a:h hidden, /a:s system, /b bare names. /a:-d selects non-directory entries. /o:n sorts by name; /p pages output; /s recurses, so scope it narrowly.

~~~cmd
tree "C:\Program Files (x86)\VMware"
tree C:\ /f | more
~~~

The first example comes from the lesson; VMware need not be installed. Its historic tree shows VMware VIX (docs, samples, versioned 32/64-bit runtime) and VMware Workstation (env, hostd, coreLocale, docroot/client/sdk, extensions/hostdiag, locale, ico, messages, OVFTool, schemas, Resources, tools-upgraders, x64). It demonstrates how a hierarchy reveals installed application components and versions, not actual evidence from the current host.

tree shows subdirectories; /f includes files; /a uses ASCII lines. Quotes preserve paths with spaces. The pipe sends text to more; Space advances a screen, Enter advances a line, Q exits. Full drive traversal may be expensive and reveal sensitive data, so prefer targeted directory listing. Example:
~~~cmd
tree C:\Academy /f /a
type C:\Academy\flag.txt
~~~
Use the authorized lab only. type prints text; do not execute unknown files.

## PowerShell equivalents

~~~powershell
Get-ChildItem -LiteralPath C:\ -Force
Get-ChildItem -LiteralPath C:\ -Directory -Force | Select-Object Name,Attributes
Get-ChildItem -LiteralPath "C:\Academy" -Force
Get-Content -LiteralPath "C:\Academy\flag.txt"
~~~

-Force includes hidden items but does not bypass ACLs; -Directory filters folders; -LiteralPath avoids wildcard interpretation; Select-Object chooses object properties; Get-Content reads file contents. PowerShell dir is an alias for Get-ChildItem, not CMD dir. Use cmd.exe /c "dir C:\ /a" if you specifically need CMD syntax from PowerShell. tree.com is an external Windows command. Use Get-ChildItem rather than recursing over the entire drive without reason. No new packages required.

## Interactive example (offline)

The companion HTML provides a clickable simulated root tree with selectable folders, attribute visibility, a sample CMD output switch and AppData scope comparisons. All data is synthetic except the separately labeled published lab answer in this lesson. The visualization does not read the real filesystem. Original diagram panels cover volume roots, folder hierarchy, shared vs per-user data, profile subfolders, architecture, component store, attributes and evidence workflow.

## Applying to UniTrack and ProTrack-MX

The existing development directories are custom project paths, not OS defaults. Review their ownership, ACLs and data classification, keep secrets out of repositories, store private configuration outside publicly served folders, and avoid using Public or a shared writable directory for sensitive data. A non-standard directory is an inventory observation; corroborate its origin with approved software inventories and logs before classifying it as suspicious. Never change permissions or remove unfamiliar folders solely because of a name. No real project changes were performed.

## References

- [HTB Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals)
- [Microsoft known folder IDs](https://learn.microsoft.com/windows/win32/shell/knownfolderid)
- [WOW64 filesystem redirector](https://learn.microsoft.com/en-us/windows/win32/winprog64/file-system-redirector)
- [DLL search order](https://learn.microsoft.com/en-us/windows/win32/dlls/dynamic-link-library-search-order)
- [Microsoft dir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir), [tree](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tree), [more](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/more), [type](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/type)
- [Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem) and [Get-Content](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-content)
- [HTB free beginner training](https://www.hackthebox.com/hacker/htb-for-beginners) and [publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines)

## Questions and Answers

### Question 1 (+20)

Find the non-standard directory in the C drive. Submit the contents of the flag file saved in this directory.

**Answer:**

~~~text
c8fe8d977d3a0c655ed7cf81e4d13c75
~~~

**Explanation:** The published lab directory is C:\Academy; flag.txt contains the answer. Use dir C:\ /a, dir C:\Academy, then type C:\Academy\flag.txt (or PowerShell Get-Content). Submit the contents, not the directory or filename.

**Sources:** [Yannis](https://yannis-mlgrn.gitbook.io/writeups/hackthebox/htb-academy-windows-fundamentals), [TheHackerWitch](https://thehackerwitch.com/hackthebox-write-up-windows-fundamentals/), [4bh1-03](https://github.com/4bh1-03/htb-academy-cjca-writeups/blob/main/Windows%20Fundamentals/README.md), [poushali-m](https://github.com/poushali-m/htb-writeups/blob/main/windows-fundamentals/README.md), [Luis Rodrigues](https://github.com/luisrodrigues154/Cyber-Security/blob/master/HackTheBox_Academy/Windows_Fundamentals/notes.md).

**Verification:** Multiple published sources agree; no assistant-run RDP, live flag retrieval, submission acceptance or XP confirmation. Learner supplied assigned target details; temporary IP and password excluded. Free-course answer publication allowed by the cited HTB guidelines. Next: submit, Mark Complete & Next, Section 3.

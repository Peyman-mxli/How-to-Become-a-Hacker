# Windows CMD reference

[Lesson](../09-Interacting-with-Windows.md) · [Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)

CMD is cmd.exe, not Windows Terminal. Interactive commands and .bat/.cmd scripts use textual output. Win+R cmd opens the shell. help, help schtasks, schtasks /?, ipconfig /? discover commands. Common commands: dir (list), cd/chdir (navigate), copy (copy), attrib (attributes), cls (clear), comp (compare). Other source commands: assoc, break, bcdedit, cacls, call, chcp, chkdsk, chkntfs, cmd, color, compact, convert. Some are state-changing; do not run them indiscriminately.

~~~cmd
schtasks /Query /FO LIST /V
ipconfig
ipconfig /all
ipconfig /displaydns
~~~
Query lists tasks, /FO sets output, /V verbose. Source describes /Create, /Delete, /Change, /Run, /End, /ShowSid; no task state changes needed. ipconfig /all detailed config; /displaydns cache; /allcompartments compartment inventory. Source also describes /release,/renew,/release6,/renew6,/flushdns,/registerdns,/showclassid,/setclassid and IPv6 class variants; changing network settings can disrupt RDP. Read-only inventory only. No actual commands executed. [schtasks](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks) · [ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig).

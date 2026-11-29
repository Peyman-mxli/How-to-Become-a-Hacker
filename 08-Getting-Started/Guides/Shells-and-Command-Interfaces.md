# Shells and command interfaces

[Lesson](../05-Common-Terms.md). User -> terminal -> interpreter -> programs/system calls -> kernel -> hardware. Terminal provides IO; shell parses commands, expansions, pipes, redirection, variables and launches programs; kernel manages resources. Bash Bourne-compatible, sh standard interface, Zsh customization, Tcsh C-shell lineage, Ksh KornShell, Fish interactive, CMD batch, PowerShell object pipeline. Windows Terminal can host each. /bin/sh may not be Bash. [GNU Bash](https://www.gnu.org/software/bash/manual/), [PowerShell](https://learn.microsoft.com/en-us/powershell/), [WSL](https://learn.microsoft.com/en-us/windows/wsl/).
```powershell
wsl -d Ubuntu
$PSVersionTable
```
Use -d distro name; PowerShell version table. Run these in appropriate context; version table is PowerShell, not Bash.
```bash
echo "$SHELL"
ps -p "$$" -o comm=
bash --version
cat /etc/shells
```
SHELL may be configured login shell, not actual process; $$ shell PID in Bash; ps -p PID -o comm= command only; cat reads login shells. If command absent check distro or shell and official documentation; no install now. Normal SSH login can provide authorized shell; exploitation can provide restricted process shell in permitted test, not automatically root. 
| Type | Initiator | Receiver | Defensive meaning |
| --- | --- | --- | --- |
| Reverse shell | Target process | Testing workstation | Target initiates connection; monitor unexpected outbound traffic. |
| Bind shell | Testing workstation | Target listener | Workstation initiates connection; restrict unexpected listening services and inbound access. |
| Web shell | Web client | Web application | Commands through HTTP; secure executable uploads, app privileges and monitoring. May run individual commands rather than interactive terminal. |
Python/Perl/Go/Bash/Java/AWK/PHP are legitimate general scripting/programming/text-processing/web tools; no shell payloads included. Use trusted login for own systems; least privilege and monitoring. [Offline explorer](../Assets/05-Common-Terms-Interactive.html). For UniTrack/ProTrack-MX use normal local CLI, restrict production execution and uploads. No commands executed.
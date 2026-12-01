# PowerShell execution policy and scope

[Lesson](../09-Interacting-with-Windows.md) · [Microsoft execution policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)

Execution policy is a safety feature, not a robust security boundary. AllSigned requires trusted signatures; RemoteSigned requires signatures for internet-origin scripts under applicable origin metadata; Restricted blocks scripts, not interactive commands; Bypass has no execution-policy prompts/blocking; Unrestricted permits unsigned scripts with applicable warnings; Undefined means no explicit setting; Default varies by OS/edition. Non-Windows PowerShell reports Unrestricted with behavior akin to Bypass. Do not weaken policy to run unreviewed code.

Precedence: MachinePolicy > UserPolicy > Process > CurrentUser > LocalMachine. First defined setting wins, not necessarily strictest. Process temporary; Group Policy takes priority. Effective policy can differ from LocalMachine.
~~~powershell
Get-ExecutionPolicy
Get-ExecutionPolicy -List
Get-ExecutionPolicy -Scope LocalMachine
~~~
Source theory: LocalMachine RemoteSigned, then Process Bypass as temporary scope example; LocalMachine unchanged. Published HTB host answer Unrestricted (four sources listed in lesson). Query actual target; never change it merely to match homework. No bypass command or policy modification required. Use application control, endpoint protections, trusted code review and least privilege for defense. No actual host query or execution.

# Legacy WMIC command reference

[Lesson](../10-Windows-Management-Instrumentation.md) · [Microsoft WMIC](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmic)

WMIC is deprecated; modern Windows may lack it. WMI infrastructure remains supported. Prefer CIM cmdlets. No installation required.

~~~cmd
wmic /?
wmic computersystem get name
wmic os list brief
wmic os get SerialNumber
~~~
Alias os = operating system; computersystem = computer system. GET chooses properties; LIST retrieves data; BRIEF limits display. /NAMESPACE namespace; /ROLE alias namespace; /NODE target; /IMPLEVEL impersonation; /AUTHLEVEL authentication; /LOCALE language; /PRIVILEGES privilege setting; /TRACE debug; /RECORD record I/O; /INTERACTIVE mode; /FAILFAST failure mode; /USER account; /PASSWORD password; /OUTPUT redirect; /APPEND append; /AGGREGATE aggregate mode; /AUTHORITY connection authority; /? help. Consult actual version help. Avoid plaintext passwords or unapproved remote queries. Source sample build 19041 and placeholder ID are not live results. Published expected OS serial in lesson. No commands executed.

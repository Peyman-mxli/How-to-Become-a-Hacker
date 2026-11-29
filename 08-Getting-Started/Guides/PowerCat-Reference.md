# PowerCat reference

[Lesson](../06-Basic-Tools.md)

PowerCat is a PowerShell-based Netcat-style networking utility mentioned as a Windows alternative. It is third-party software, not built-in PowerShell, and can be abused; inspect source and provenance, follow approved execution policy, avoid executing unreviewed downloads. Official project https://github.com/besimorhino/powercat ; verify current maintenance and compatibility before adoption. No install or execution today; no remote command or shell payloads. Windows built-in read-only Get-NetTCPConnection -State Listen and Get-NetUDPEndpoint can inspect local sockets without importing scripts. PowerShell version via $PSVersionTable. If script blocked by policy, consult administrator rather than bypassing controls. For owned project development prefer existing standard tools when sufficient.

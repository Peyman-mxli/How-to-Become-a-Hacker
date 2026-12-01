# Read-only authentication policy inspection

[Lesson](../08-NTLM-Authentication.md)

## Defensive interpretation and optional read-only reference

Pass-the-hash refers to misuse of reusable NT credential material without knowing its password. Relay concerns forwarding an authentication exchange in an applicable context. Offline guessing tests candidates against stolen verification material. These are different risks, not interchangeable actions. Do not reproduce the supplied remote credential-use example or publish real hashes, users or addresses. Strong unique passwords, disabling legacy LM/NTLMv1 where supported, reducing NTLM dependencies, applicable SMB signing, extended protection, protected administrative identities, Credential Guard where supported, least privilege and endpoint monitoring reduce risk. Signing and channel binding apply to specific protocols; do not assume a single switch eliminates every relay risk. Plan and test compatibility before changing authentication policy.

Optional local policy metadata commands, not required or executed:
~~~powershell
Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name LmCompatibilityLevel -ErrorAction SilentlyContinue
Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon' -Name CachedLogonsCount -ErrorAction SilentlyContinue
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624,4625} -MaxEvents 10 |
    Select-Object TimeCreated,Id,ProviderName
~~~
Missing registry value is not proof of effective policy; defaults, domain policy and OS version matter. Event availability depends on auditing/permissions; event ID alone does not identify NTLM or compromise. No registry secret reads, extraction, login attempts, network scans or software installs.

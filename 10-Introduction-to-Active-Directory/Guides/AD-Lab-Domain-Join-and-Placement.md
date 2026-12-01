# Domain join and computer placement

[Lesson 15](../15-AD-Administration-Guided-Lab-Part-II.md)

A Windows domain join establishes a machine account and shared machine secret with the domain. Verify hostname, intended domain, DNS/DC discovery, credentials and authorization before joining. Use an approved account with delegated join rights where possible instead of standing domain administrator credentials. The isolated lab supplied an administrator account.

The join operation may require reboot to activate membership. Read HasSucceeded where possible, restart, and reconnect with the approved local or domain identity. A local administrator does not automatically have domain rights.

| Evidence | What it proves |
|---|---|
| PartOfDomain=False / WORKGROUP | Current workgroup baseline |
| HasSucceeded=True | Join operation succeeded |
| PartOfDomain=True after restart | Local membership state |
| Get-ADComputer | Directory object exists |
| CanonicalName and DistinguishedName | Actual directory location |
| Test-ComputerSecureChannel=True | Machine trust works at test time |

CN=Computers is the default container in an unredirected domain, not an OU. Move a verified object only to an approved existing OU (or create an approved missing OU after parent validation). OU placement enables policy scope; it does not guarantee application, authorization or behavior. A GPO link is distinct from an OU. An empty direct-link list does not rule out inheritance.

The supplied lesson described System Properties and ADUC alternatives. I performed PowerShell join and move, not GUI or remote join. No computer deletion was needed. In a separate authorized decommissioning process, coordinate unjoin, disable/retention/deletion and recovery rather than deleting an active machine object blindly.

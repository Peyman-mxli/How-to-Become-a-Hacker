# FSMO operations and domain time

[Lesson](../06-Active-Directory-Functionality.md) · [Microsoft FSMO roles](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles) · [Windows Time](https://learn.microsoft.com/en-us/windows-server/networking/windows-time-service/how-the-windows-time-service-works)

| Role | Scope | Responsibility | Outage considerations |
|---|---|---|---|
| Schema Master | Forest | Coordinates changes to the forest-wide schema; updates then replicate. | Schema modifications unavailable while owner unavailable. |
| Domain Naming Master | Forest | Coordinates additions/removals of domains and namespace references. | Domain additions/removals may be blocked. |
| Relative ID (RID) Master | Domain | Allocates nonoverlapping RID pools to writable DCs. | New security principal creation may fail after local pools run out. |
| PDC Emulator | Domain | Time hierarchy, password-change coordination, lockout processing and compatibility. | Time, recent-password and administrative functions can be impaired. |
| Infrastructure Master | Domain | Maintains cross-domain references to object SID and DN where needed. | Cross-domain reference updates may become stale in applicable configurations. |

Assignments = 2 + 3 × domains. RID pools distinguish principal SIDs under the issuing domain SID; local pool availability matters during owner outage. PDC emulator coordinates domain time, recent passwords and lockout, not all authentication. Forest-root PDC normally sources authoritative time from a reliable source. Infrastructure role maintains cross-domain references in applicable configurations; all-GC domains or enabled Recycle Bin change its significance. Unresolved SIDs are not conclusive evidence of role failure. No role changes or time changes.
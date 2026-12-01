# Trust types and authorization

[Lesson](../06-Active-Directory-Functionality.md) · [Microsoft trust types](https://learn.microsoft.com/dotnet/api/System.DirectoryServices.ActiveDirectory.TrustType) · [Trust direction](https://learn.microsoft.com/dotnet/api/System.DirectoryServices.ActiveDirectory.TrustDirection)

| Trust | Scope/direction | Role |
|---|---|---|
| Parent-child | Automatic two-way transitive | Parent and child in same forest |
| Cross-link / shortcut | One-way or two-way; transitive within forest | Optimizes authentication between domains without traversing longer normal path |
| External | One-way or two-way; nontransitive | Specified domains in separate forests; SID filtering is relevant |
| Tree-root | Automatic two-way transitive | Forest root and additional tree root |
| Forest | One-way or two-way; forest-transitive | Forest roots; extends to participating domains, not a third forest automatically |
Resource domain A trusts account domain B; eligible B identities may authenticate to A resources, not automatically be authorized. Opposite arrows for trust and access in this notation. External trusts do not extend automatically to children, forest trusts do not extend automatically to third forests. Shortcut improves authentication route; not equivalent to privilege grant. Review SID filtering, selective authentication, approved ACLs and lifecycle of merger-related trusts. No live enumeration or trust changes.
# AD deletion and recovery lifecycle

[Lesson](../04-Active-Directory-Terminology.md) · [Delete operation](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/6c21dd2f-40cd-4963-90a2-a7f657f319a4) · [Lifetime](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/1887de08-2a9e-4694-95e2-898cde411180)

Deleted Objects is the container. Without Recycle Bin: live -> tombstone (many attributes stripped) -> garbage collection. With Recycle Bin: live -> deleted-object (more attributes/links preserved) -> recycled-object -> garbage collection. The course associates 60/180 day defaults with historical configurations; actual forest settings matter. If msDS-DeletedObjectLifetime unset, use tombstoneLifetime. Recovery needs permissions, compatible state and documented procedure; tested backups still essential. Recycle Bin introduced Server 2008 R2. No objects deleted, restored or features enabled.

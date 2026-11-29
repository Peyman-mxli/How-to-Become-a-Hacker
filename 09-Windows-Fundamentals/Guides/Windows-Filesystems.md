# Windows filesystem comparison

[Lesson](../03-File-System.md) · [Microsoft comparison](https://learn.microsoft.com/en-us/windows/win32/fileio/filesystem-functionality-comparison) · [exFAT specification](https://learn.microsoft.com/en-us/windows/win32/fileio/exfat-specification)

FAT12/16 are legacy, FAT32 is widely compatible but stores individual files of at most 4 GiB minus one byte. FAT32 allocation entries are 32 bits wide, with 28 cluster-address bits. exFAT supports large files and broad modern removable-media compatibility; standard exFAT and FAT32 lack native NTFS ACLs and metadata journaling. NTFS supports granular security descriptors, large files, metadata journaling, compression and EFS on supported editions. NTFS compatibility on non-Windows devices varies. A journal repairs filesystem consistency; it does not guarantee unsaved data recovery or replace backup/audit logs. ReFS is another Windows-supported format in eligible configurations.

Example: a 6 GiB archive cannot be a single FAT32 file; exFAT/NTFS can hold it if space and device support are sufficient. Choose NTFS for Windows-local granular access and exFAT when transferring large files across compatible devices. Formatting is destructive; no format operation is required.

~~~powershell
Get-Volume | Select-Object DriveLetter,FileSystem,SizeRemaining,Size
~~~

~~~cmd
fsutil fsinfo volumeinfo C:
~~~

The latter may require elevation. Both are inventory examples; no execution claimed. For protected student data, use access control, encryption and backups as separate controls.

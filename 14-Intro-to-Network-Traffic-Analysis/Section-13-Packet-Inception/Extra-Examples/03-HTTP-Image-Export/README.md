# Export and compare two harmless images

[Examples](../README.md) | [Classroom](../../README.md)

Open synthetic image capture, follow each GET/200 stream, File > Export Objects > HTTP, save two images into a separate empty directory. Expected JPEG 1112 bytes, PNG 245 bytes. Compare `sha256sum` for each pair or PowerShell Get-FileHash. If mismatch, inspect reassembly, selected row, response length, and file path. Never execute an unknown export. Do not confuse a whole raw TCP stream with a decoded object.

Record observations, scope, limitations and cleanup steps. Original optional material, no course answer sheet.

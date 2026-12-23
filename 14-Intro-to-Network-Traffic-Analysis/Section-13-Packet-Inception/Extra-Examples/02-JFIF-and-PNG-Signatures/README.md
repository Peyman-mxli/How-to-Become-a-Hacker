# Find two different image formats

[Examples](../README.md) | [Classroom](../../README.md)

Run the image fixture generator, search `frame contains "JFIF"`, then find HTTP image content types and Export Objects. JPEG reference begins FF D8 and includes JFIF; PNG begins 89 50 4E 47 0D 0A 1A 0A. Both show the same original geometric drawing; JFIF is not expected in the PNG. A string in an unrelated HTTP text object may also match. Record actual matches and compare reference hashes.

Record observations, scope, limitations and cleanup steps. Original optional material, no course answer sheet.

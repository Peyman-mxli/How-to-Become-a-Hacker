# Export a tiny HTTP response body

[Examples](../README.md) | [Classroom](../../README.md)

Generate the Section 3 fixture using the instructions in [chapter 8](../../08-Offline-Lab-and-Evidence.md). Select File > Export Objects > HTTP; choose the object associated with /health and save as health-body.bin to a new directory. Expected object contents are OK (2 bytes, 4f 4b). Compare SHA-256 against the comparison generator. If the GUI shows no objects, verify the HTTP dissector, capture completeness, reassembly preferences and version; do not label an empty export success. Close the object dialog and preserve the input.

## Validation and cleanup

Record the input, filter, observed result and limitation. Distinguish fictional calculations and predicted fixture outputs from actual observations. Keep only non-sensitive notes; remove the disposable files if no longer required.

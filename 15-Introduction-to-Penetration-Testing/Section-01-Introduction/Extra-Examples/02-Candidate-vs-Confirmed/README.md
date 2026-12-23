# From candidate to confirmed finding

[Examples](../README.md)

Use a fictional dependency inventory that labels LibWidget 2.0 as outdated. No real component or advisory is represented. Case A: banner reports 2.0; case B: signed inventory confirms an affected build based on a hypothetical advisory; case C: an authorized dummy-only regression test shows expected deny but observed allow.

**Procedure:** label A as candidate, B as strong contextual evidence (confirm patch/backport status), C as confirmed behavior for the tested case. Write which evidence supports each, and which conclusion is unsupported. **Expected:** no claim of compromise from a banner alone. **Troubleshooting:** compare actual deployed versions, advisory applicability, and test prerequisites; keep unknowns explicit. No network calls; delete temporary notes when done.

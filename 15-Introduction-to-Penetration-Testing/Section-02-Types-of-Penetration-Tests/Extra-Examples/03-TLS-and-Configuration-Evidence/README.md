# TLS and configuration evidence triage

[Examples](../README.md)

Fictional entries: D01 certificate date expired on the evaluation date; D02 certificate is valid but hostname does not match; D03 certificate warning unknown cause; D04 admin rules broader than intended according to a sanitized fictional policy. **Procedure:** label each observation independently. D01 supports validity-date issue, D02 name mismatch, D03 candidate requiring chain/time/name evidence, D04 possible policy deviation. **Expected:** do not label all as obsolete TLS or confidentiality breach. Describe corrective renewal/name/trust checking for each relevant condition and review rule justification. **Validation:** compare intended state to renewed certificate and test configuration, using approved future data. No network calls. **Cleanup:** discard mock observations.

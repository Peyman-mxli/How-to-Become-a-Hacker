# Explained model answers — Analysis in Practice

[Practice exam](Exam.md) | [Classroom](../README.md)

Each numbered answer explains the reasoning, rather than merely naming a term. Equivalent technically sound language is acceptable. Questions and model answers are original, with fictional scenarios; they are not restricted HTB questions.

## 1. A user reports blocked uploads yesterday afternoon. Define the first descriptive analysis record.

**Model answer:** Record the symptom, assets, responsible service, authorized observation points and normalized time window. Include expected behavior and alternative explanations.

## 2. A capture contains a GET request but the response is absent. What diagnostic conclusions are justified?

**Model answer:** Only the observed request is established. Missing response could mean capture gap, filtering, server failure or no reply. Check server logs and other evidence before claiming success.

## 3. A historical flow has 30 MB of data. Can the analyst reconstruct the exact file from that number?

**Model answer:** No. Flow volume alone is not payload. Look for authorized packet capture or application/endpoint evidence; avoid claiming file identity.

## 4. Intervals between connections are 120, 121 and 119 seconds. Calculate the mean and interpret.

**Model answer:** Mean = 360/3 = 120 seconds. Regular activity may be a health check, scheduled task or suspicious periodic communication. Corroborate destination and process.

## 5. Give one concrete distinction between diagnostic and predictive analysis.

**Model answer:** Diagnostic asks why the observed past event occurred; predictive estimates possible future behavior with method, horizon and uncertainty. A narrative summary alone is not prediction.

## 6. A report states 'host infected' based solely on a filename in a URL. Rewrite as defensible evidence.

**Model answer:** Observed a request for a named resource at the sensor and time. Transfer success and execution are unverified; review response body and endpoint telemetry.

## 7. What should a prescriptive recommendation include for isolation of a confirmed affected host?

**Model answer:** Evidence rationale, authorized owner, operational impact, preservation, containment scope, rollback/exception criteria, and verification after action.

## 8. Why is peer review valuable when investigating an uncommon event?

**Model answer:** Another analyst can check filters, time windows, role mapping, missing evidence and alternative explanations. Trace conclusions to observations and refine the investigation.

## References

- https://csrc.nist.gov/pubs/sp/800/61/r3/final
- https://www.rfc-editor.org/rfc/rfc9110

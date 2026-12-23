# Selecting a test strategy

[Classroom](README.md)

Choose a test by its question, not by assuming one label is best. The organization should know what coverage it is buying, what evidence it expects and which activities require additional consent.

| Objective | Possible starting choice | Additional evidence |
|---|---|---|
| Assess visible public edge | External black-box | Owner-confirmed target list and observation limitations |
| Test customer account boundary | External gray-box | Seeded role matrix with fiction-only data |
| Find policy implementation root cause | White-box review | Source revision, deployment version and regression case |
| Assess exposure after internal access | Internal gray-box | Approved internal foothold and permitted roles |
| Compare architecture against allowed flows | Internal white-box | Intended map, actual sanitized rule export |
| Evaluate visitor procedures | Separately approved physical assessment | Observer checklist and no real credential collection |

Black-box is not the same as covert testing. NIST's older methodology describes overt/covert separately, concerning staff awareness. Even a covert exercise requires authorized management consent, a trusted coordination channel, stop conditions and safe notification logic. Do not use historical white-hat/black-hat terminology as a synonym for white-box/black-box.

## Planning artifacts
Define explicit approved assets, vantage, initial knowledge package, allowed test accounts, excluded actions, phases, version/build, timeline, incident stop contact, data retention, reporting recipient and retest expectations. For multi-phase tests, log when extra information is released. If realism is important, complete independent black-box observations before providing design context; alternatively separate teams. Do not assume a combined approach is comprehensive or that repeated tests are independent.

### Example
A small fictional school needs a pre-release role-control review. A targeted gray-box test using approved dummy accounts and white-box code review may answer this more efficiently than pure discovery. A public-facing edge concern may require an additional independent view. Time and budget vary widely; no universal cost or duration ranking is implied.

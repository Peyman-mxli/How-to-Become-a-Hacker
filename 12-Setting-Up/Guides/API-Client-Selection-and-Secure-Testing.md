# API client selection and secure testing
| Client | Best fit | Tradeoff |
|---|---|---|
| curl | Scripts and CI | Manual formatting |
| Curlie | Interactive terminal debugging | Wrapper and human display |
| HTTPie | Readable CLI requests | Separate client |
| Postman | Collections, GUI, collaboration | More features and data-governance considerations |
| Posting | Keyboard-driven local collections | Version-specific formats and shortcuts |

Use local fixture for teaching; no third-party requests necessary. For UniTrack and ProTrack-MX, use staging/test credentials and approved endpoints, test expected authorization and input validation, retain redacted evidence. Never publish access tokens, private URLs, cookies, personal data or production collection exports. Do not send confidential URLs to external scanning services. Use versioned local request templates, secret references, deterministic assertions and bounded timeouts. No project changes or live security assessment.

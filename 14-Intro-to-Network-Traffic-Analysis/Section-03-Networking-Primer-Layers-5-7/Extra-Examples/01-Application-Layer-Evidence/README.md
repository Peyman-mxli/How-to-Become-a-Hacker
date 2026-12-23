# Worked example — Follow a fictional HTTP transfer without overclaiming

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Synthetic transcript
A client sends GET /manual.txt; a server replies 206 Partial Content, Content-Range: bytes 0-4/10, body HELLO. No second response is visible.

## Interpretation
The observed response provides five of ten bytes; it does not prove the second half was transferred or that the file exists on disk. A complete capture could contain additional requests; capture scope and endpoint logs matter. HTTPS without authorized plaintext access normally hides body contents.

## Offline practice
Use the classroom generator as described in [its instructions](../../README.md), not a real public server. In Wireshark filter decoded HTTP requests/responses with `http.request` and `http.response`; identify request URI and response status. Follow the relevant reconstructed TCP stream only, documenting capture gaps. A port number alone is not sufficient. Compare the fictional range example with the actual generated fixture and keep them distinct.

## Self-check
If the server replies bytes 5-9/10 with WORLD in a verified matching response, the two ranges can combine to HELLOWORLD, assuming no gaps or inconsistent resource versions. Even then network transfer does not establish execution. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110)

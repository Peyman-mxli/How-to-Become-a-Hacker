# Proxy visibility, TLS and privacy

[Deep-dive index](../README.md) | [Classroom](../../README.md)

A proxy configured to inspect HTTPS typically terminates one TLS connection and uses another for the destination. Trusting a test CA changes the browser's security assumptions. Isolate such configuration to an approved lab profile, avoid personal browsing and protect captured content. Without appropriate visibility, encrypted traffic cannot be assumed readable. An intercepting proxy is not a grant of permission or automatic vulnerability validator. The classroom uses static messages; no CA installation or traffic interception.

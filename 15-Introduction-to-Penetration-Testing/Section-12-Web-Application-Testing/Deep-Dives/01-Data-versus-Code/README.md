# Separate data from executable syntax

[Deep-dive index](../README.md) | [Classroom](../../README.md)

The correct control depends on the destination parser. SQL binding separates values from query structure; safe rendering keeps text from becoming markup or script; library operations avoid the OS command interpreter. Input validation supports business constraints but cannot substitute for every context-specific boundary. Avoid universal escaping or character blocklists. Review dangerous sinks, driver semantics and least privilege.

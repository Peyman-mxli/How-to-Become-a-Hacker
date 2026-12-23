# Versioned scope change control

[Deep-dive index](../README.md) | [Classroom](../../README.md)

A practical scope amendment includes the previous revision, requested change, justification, owner/authority, dependencies, method limits, time bounds, updated exclusions, safety/recovery review, approver and effective timestamp. Keep a revision history. Pending proposed additions are not in scope.

Example: revision 1 excludes backup storage; revision 2 proposes configuration review but is unsigned. Continue treating storage as excluded. Even a signed revision must be checked against updated timing and owner constraints. An emergency stop overrides both versions until proper restart approval. Use least privilege and negative tests of the scope register with fictional records.

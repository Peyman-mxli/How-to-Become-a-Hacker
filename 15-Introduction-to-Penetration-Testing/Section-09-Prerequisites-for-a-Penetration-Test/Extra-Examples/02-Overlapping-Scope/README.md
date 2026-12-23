# A shared service and exclusions

[Example index](../README.md) | [Classroom](../../README.md)

The fictional staging application uses payment services operated by another company. The SoW allows manual review of the staging app but excludes the provider and production. An interface points to the external provider.

Decision: do not contact the provider through testing. Route the dependency to the owner for clarification, use an approved simulation if available, and mark third-party validation excluded. A link does not extend scope.

**Learning check:** name the missing evidence, the responsible role and the next non-invasive action. This scenario is fictional; do not treat it as an executed lab.

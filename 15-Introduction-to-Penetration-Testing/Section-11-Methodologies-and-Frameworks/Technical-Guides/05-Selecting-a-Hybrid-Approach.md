# Selecting and combining approaches

[Classroom](../README.md)

Method selection begins with the client's objective, target type, knowledge level, authorized techniques and time budget. Black-box testing starts with limited target information; white-box receives extensive context; gray-box receives selected data and access. None grants automatic access to other assets. Choose a lifecycle backbone and add specialized catalogs only where relevant.

| Engagement | Backbone | Additional lens |
|---|---|---|
| Web application with code review | PTES or assessment plan | WSTG + architecture/authorization |
| Enterprise infrastructure | PTES or NIST assessment planning | Relevant ATT&CK defensive hypotheses |
| Governance-oriented assessment | NIST SP 800-115 | Specialized tests when approved |
| Detection tabletop | Defined test plan | ATT&CK behavior and telemetry mapping |

Use a hybrid crosswalk rather than duplicating tests merely because several frameworks mention the same activity. One scoped test can have several references but one evidence record. Report planned, executed, confirmed, inconclusive and excluded separately. A framework is not a warranty: depth, resources, environment and test permissions shape coverage.

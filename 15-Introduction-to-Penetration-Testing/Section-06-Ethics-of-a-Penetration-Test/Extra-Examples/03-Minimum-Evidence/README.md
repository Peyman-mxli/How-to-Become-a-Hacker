# Sensitive evidence

[Examples index](../README.md) | [Classroom](../../README.md)

Scenario: a fictional seeded role matrix shows test user A retrieving dummy record B. A separate fixture contains a mock personal-data column.
1. Write policy expectation: A can read A, cannot read B.
2. Select test-account IDs and non-sensitive expected/observed result.
3. Exclude the unnecessary column; separate private evidence from public summary.
4. Describe mitigation: server-side per-resource checks, positive and negative regression tests.

Expected result: a finding supported by one minimal synthetic violation without real records. Validate that no names, tokens or secrets are in the public copy. Cleanup: retain only the original fictional exercise.

All outcomes above are illustrative; the learner has not executed the exercise.

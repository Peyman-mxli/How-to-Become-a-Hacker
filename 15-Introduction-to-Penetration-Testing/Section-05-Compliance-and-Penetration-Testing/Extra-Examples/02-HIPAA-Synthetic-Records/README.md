# Healthcare risk and ePHI

[Classroom](../../README.md)

## Prerequisites and scope

Text editor and supplied fictional scenario. No payment data, real identities, network access, real assessment, or paid resource.

## Scenario

Two dummy patient-account roles; test policy says role A must not access B's dummy record. Mock result violates policy.

## Walkthrough

1. Record relevant entity, asset, source/version and assumptions.
2. Map to risk analysis and safeguard evaluation; record condition, confidentiality risk and owner. Verify proposed versus operative regulations. Plan safe server-side authorization correction and retest.
3. Identify evidence owner and one unresolved issue, using [worksheet](../../Evidence-Worksheet.md).
4. Compare your output with the illustrative interpretation.

## Expected result

Fictional role-access failure, not evidence of real ePHI exposure or automatic HIPAA violation.

## Error to avoid

Never use patient data in this exercise or suggest that MFA alone fixes object authorization.

## Cleanup and verification

Keep fictional records only; remove disposable local copies if no longer needed. Check scope, requirement applicability and limitation before drawing a conclusion.

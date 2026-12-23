# Explained answer key

[Exam](Exam.md) | [Classroom](../README.md)

Award two points for the requested distinction and reasoning, one for partial correctness, zero for incorrect or absent response. For question 11 award one per correct calculation with its denominator. Suggested independent mastery threshold: 18/24, not an HTB grade.

## 1. An auditor is assigned to inspect an internet portal with source and deployment documentation. Which two dimensions describe the engagement? Explain.

External perspective and white-box knowledge. The network position and information package are independent; written scope remains mandatory.

## 2. Why might an authorized internal test start without a topology map? What does this mean for coverage?

A limited-knowledge internal context models a tester with an approved network position but little design insight. Discovery takes time and hidden systems may not be covered.

## 3. A reviewer receives a fictional customer account and an API outline. Why can this configuration enable targeted role testing?

The selected context defines a gray-box model, allowing explicit comparison against the approved role policy. It does not grant access outside the test account or scope.

## 4. Compare one strength and limitation of source-assisted and observed-behavior-only tests.

Source-assisted review can find design root causes but can use outdated code. Observed-behavior tests show behavior in a specific deployment but cover only tested cases.

## 5. Explain why an internal vantage is not sufficient evidence of application authorization.

Network position is separate from identity and resource permission. Applications must enforce intended policy regardless of network origin.

## 6. A team finishes an independent external assessment and later receives source. How should results be labeled?

Record phase boundaries, prior information and newly released context. Later findings are source-assisted and not independent of knowledge from prior phases.

## 7. A server certificate is expired. Does that prove SQL injection or plaintext disclosure? Why?

No. Expiration is a certificate validity finding; database input handling and transport behavior require separate evidence.

## 8. An environment uses guest wireless and a corporate segment. What distinction should an assessor evaluate within approval?

Wireless access authentication, link protection, authorized network flows and guest isolation are separate. Evaluate intended versus approved actual policy without assuming a breach.

## 9. Explain two safe controls for a fictional visitor process and two for exposed material.

Independent entry authorization and visitor registration/escort; clean desk and clear screen/secret handling. Use tabletop evidence, not actual unauthorized entry.

## 10. A staff-only exercise is proposed within a network test. What must happen before expanding activity?

Obtain explicit approval for human/physical activities, scope, safety, data handling and escalation. Network test consent is insufficient.

## 11. Six planned cases, four observed, three matches: calculate coverage and observed match rate.

4/6 = 66.67% planned-case coverage; 3/4 = 75% match rate among observed cases. Two remain unmeasured; neither percentage claims exhaustive security.

## 12. A scanner banner and sanitized configuration disagree about patch version. How do you report this?

Treat status as uncertain, obtain correct deployed build and vendor/advisory context, check backports and authorized validation; record uncertainty rather than confirm a finding.

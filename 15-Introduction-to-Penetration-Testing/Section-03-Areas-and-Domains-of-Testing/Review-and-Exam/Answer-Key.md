# Explained model answer key

[Exam](Exam.md) | [Classroom](../README.md)

Award 2 points for correct distinctions and requested rationale, 1 for partially correct, 0 for incorrect/absent reasoning. Question 12: one point per correct ratio with denominator. Suggested independent mastery threshold 21/28, not HTB grading.

## 1. A team reviews a firewall rule and an application's resource permissions. Which two control layers are involved?

Network segmentation/reachability and application authorization. One does not prove the other.

## 2. An open port was found in approved evidence. Why is that not automatically a vulnerability?

A listening service may be intended. Verify protocol, version/configuration, authorization, exposure and applicable weakness before concluding.

## 3. Explain the difference between authentication and object-level authorization in an API.

Identity is established by authentication; authorization determines whether that actor can perform the action on the named resource.

## 4. A browser hides the teacher-only button from a student. What additional evidence is needed?

Server-side actor/role/resource enforcement, an approved test of seeded allowed and denied cases, and build context. UI is not enforcement.

## 5. Why does a mobile app need separate storage and transport controls?

Data at rest and data in transit encounter different risks. Platform protection and correct certificate validation address different boundaries.

## 6. A customer runs a managed database. Why must responsibility be verified per service?

Provider/customer duties vary by service/model; customers generally govern data/identity and configuration while provider manages underlying service components. Confirm actual agreement and service documentation.

## 7. Explain why encryption of an object store is insufficient evidence of correct access policy.

Encryption and authorization address different risks. Validate resource permissions and identity separately.

## 8. How can an awareness exercise evaluate employee reporting without sending actual deceptive messages?

Use an approved tabletop script, dummy materials, clearly agreed participants and a reporting/decision checklist; minimize data.

## 9. An unknown access point appears in an inventory. What conclusion is justified?

Candidate requiring owner/authorization verification, not proof of rogue activity; do not probe out-of-scope networks.

## 10. Describe two differences between static and dynamic analysis.

Static inspects artifacts without execution; dynamic observes running behavior on a particular build and inputs. Their limitations differ and findings can corroborate.

## 11. A software robustness test causes a crash. Does this establish security impact? Explain.

No. It establishes an observed failure under the test conditions; investigate cause, reachability, impact and mitigations within scope.

## 12. A fictional plan has nine proposed cases, eight authorized, five observed and four matches. Calculate coverage and match rate.

5/8 = 62.50% of authorized cases observed; 4/5 = 80% among observed. Three authorized pending, one excluded.

## 13. Mobile and browser clients show the same confirmed backend rule error. Should they be counted as two root causes?

Not automatically. Correlate identity, build and evidence; record one common root cause if supported with multiple affected contexts.

## 14. Give an appropriate scope boundary for a cloud-hosted school portal spanning web, mobile and external email.

Specify authorized owned test app, mock user data and permitted resource policies; exclude vendor email/provider services absent separate consent; document roles, timing and evidence.

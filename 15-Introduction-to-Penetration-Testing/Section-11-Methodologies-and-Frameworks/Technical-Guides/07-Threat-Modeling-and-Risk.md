# Threat modeling, relevance and risk

[Classroom](../README.md)

Threat modeling asks what is valuable, how trust boundaries work, which threats are plausible, and whether planned checks are permitted and meaningful. Identify assets, stakeholder roles, data flows, security objectives, trust boundaries and control assumptions. Separate intended architecture from observed implementation.

A fictional local education portal processes synthetic learner records. Threat hypothesis: missing backend object authorization could expose records outside an intended role. Relevant WSTG category: authorization; relevant control objective: per-request object access policy. An ATT&CK identity behavior might be relevant to a separate detection exercise, not necessarily to every authorization weakness. Do not force every web bug into an ATT&CK technique.

Assess likelihood and impact in context, not from catalog labels. Sensitive healthcare/industrial data or critical services may require exclusion, specialist involvement, privacy handling and safe validation limits. Regulations like HIPAA only apply where the responsible organization determines applicability; no medical data or live clinical systems are part of this exercise.

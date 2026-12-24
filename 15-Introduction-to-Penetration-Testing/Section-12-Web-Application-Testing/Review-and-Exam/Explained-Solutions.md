# Explained solutions and rubric

[Exam](Practice-Exam.md) | [Classroom](../README.md)

Award one point for correct response and one for reasoning. Accept equivalent technically accurate explanations.

## 1. Name the three logical application tiers.

Presentation, application/backend, database/data tier.

## 2. Must the three tiers be on three separate devices?

No. They are logical responsibilities; deployment may vary.

## 3. Where should a student record's access policy be enforced?

Backend/server using trustworthy identity and object authorization, not browser-only checks.

## 4. What does HTTPS protect?

The transport channel with TLS; it does not prove application-level security or permission.

## 5. What does a 200 status prove about authorization?

Only response success semantics. Compare expected policy with verified actual results.

## 6. Distinguish authentication and authorization.

Identity verification versus allowed action/resource.

## 7. How does database parameter binding prevent a class of SQL injection?

It separates query structure from bound values. It does not replace object authorization.

## 8. Are parameter placeholders normally used for arbitrary SQL identifiers?

No. Values can be bound; dynamic identifiers need fixed allowlists/appropriate driver facilities.

## 9. Why is simply sanitizing input not enough for SQL injection or XSS?

Different interpreters and contexts require different boundaries; use binding and context-specific safe rendering.

## 10. What is the preferred way to avoid OS command injection?

Use a direct library/API instead of invoking a command interpreter when possible.

## 11. Does disabling shell interpretation eliminate all argument risks?

No. Executables can interpret options and paths; constrain arguments and privileges.

## 12. Name three session lifecycle controls.

Examples: unpredictable identifiers, expiry, regeneration after login, revocation/logout and secure transport.

## 13. What does HttpOnly do and not do?

Limits ordinary JS access to cookie; does not prevent all XSS effects or unauthorized actions.

## 14. How does SameSite relate to CSRF?

It constrains certain cross-site cookie sending but is not a complete CSRF defense.

## 15. Why is textContent suitable for showing ordinary user text?

It adds literal text to a normal DOM element instead of parsing HTML; avoid executable contexts.

## 16. Which free tools can examine HTTP and browser behavior?

Burp Community or ZAP for authorized proxy analysis and browser DevTools for client-side inspection.

## 17. Why carefully isolate a test proxy's TLS trust configuration?

It changes trust assumptions and may expose plaintext of personal traffic; use dedicated approved lab context.

## 18. What makes a professional web security finding useful?

Scope, expected vs actual evidence, realistic impact, prioritized remediation, limitations and safe retest conditions.

No self-study score constitutes actual HTB completion or proof a real application is secure.

# Explained answers and marking guidance

[Exam](Practice-Exam.md) | [Classroom](../README.md)

Award one point for the correct answer and one for reasoning. Accept equivalent accurate explanations. Revisit topics needing more evidence.

## 1. Why is rapid learning more important than memorizing every IT product?

Technology changes and environments differ. Transferable foundations and evidence-driven learning make unfamiliar systems understandable.

## 2. Distinguish TCP from UDP.

TCP offers reliable ordered byte-stream delivery; UDP carries datagrams without TCP's built-in reliability/order. Application protocols may add their own behavior.

## 3. How many address values are in 192.0.2.32/27?

32 (2^5). Ordinary network and broadcast addresses are .32 and .63.

## 4. Why doesn't a route establish permission to test?

Routing shows potential reachability, not ownership or authorization. Written scope remains independently required.

## 5. Name two OS skills and a way to gather read-only evidence.

Example: process identity via local process metadata; permissions via local documented access attributes. Interpret platform and limitations.

## 6. Why parse CSV with a library rather than splitting on commas?

Quoting and delimiters vary; a parser respects record structure. Validate schema and malformed input.

## 7. How do authentication and authorization differ?

Authentication verifies identity; authorization decides which resource/actions are allowed for that identity.

## 8. Does HTTPS prevent SQL injection or missing object access checks?

No. TLS protects transport; server-side logic and query handling need their own controls.

## 9. What mitigates SQL injection and XSS?

Parameterized queries for SQL; context-appropriate output encoding and safe rendering for XSS. Defense in depth and tests support both.

## 10. Does a crash prove an exploitable buffer overflow?

No. Determine the mechanism and constrained impact with appropriate authorized evidence.

## 11. Choose a tool for interpreting a saved packet capture and explain one limit.

Wireshark; capture position, encryption, truncation and packet loss can restrict what is observable.

## 12. What should happen after a scanner reports a possible weakness?

Treat it as a candidate, corroborate using authorized evidence, evaluate context and limitations; do not assume exploitability.

## 13. A 403 appears. What makes a good analytical next step?

Compare expected policy and competing hypotheses using permitted log/context evidence; avoid a conclusion from the status alone.

## 14. How should an executive summary differ from a technical finding?

Focus executive text on risk and action; include technical detail, evidence, scope and feasible remediation for engineers.

## 15. A study plan has 300 min, with 80+120+60 allocated. What remains and what is not proven?

40 minutes remain. Allocated time proves no actual learning or execution.

## 16. Why is emotional intelligence useful when disclosing findings?

Calm respectful communication reduces blame and improves cooperation, prioritization and accurate response.

## 17. What if a requested test is out of scope or beyond your competence?

Hold, communicate the gap and seek explicit approval or specialist help; do not improvise on critical systems.

## 18. A prior module is documented completely but labs lack evidence. How should skill status be recorded?

Documentation complete, practical verification pending; do not claim platform completion or mastery without evidence.

Results are self-study only, not an HTB assessment or a certification.

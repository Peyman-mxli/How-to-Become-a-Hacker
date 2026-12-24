# Database injection mechanisms and prevention

[Classroom](../README.md)

SQL injection occurs when data is interpreted as query syntax. Validation checks expected input, while parameter binding separates query structure from values. Use a database driver's parameterized interface, not string interpolation. Additional controls include least-privilege database identities, safe error responses, known allowlists for dynamic identifiers and regression tests.

```python
row = db.execute("SELECT title FROM courses WHERE name = ?", (name,)).fetchone()
```

This uses SQLite's question-mark placeholder and a one-element tuple (trailing comma). Other drivers use different placeholder conventions. The value is bound, not concatenated into SQL. Parameter binding covers values, not arbitrary table/column identifiers; use a fixed allowlist for those. A prepared query does not enforce business authorization by itself. NoSQL APIs also need safe construction: validate types, prevent uncontrolled operator objects, restrict query privileges.

The classroom script uses an in-memory SQLite database with fictional course names, including apostrophes and punctuation, to verify exact matching and unknown-course behavior. No SQL attack payloads, remote connections or production data. See [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).

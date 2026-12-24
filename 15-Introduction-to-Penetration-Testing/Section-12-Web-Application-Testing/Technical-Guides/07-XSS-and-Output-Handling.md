# Cross-site scripting and contextual output handling

[Classroom](../README.md)

XSS arises when untrusted information reaches a browser context where it is interpreted as executable code. Reflected, stored and DOM-based descriptions help locate data flow; categories can overlap. Avoid rendering arbitrary markup. Use framework automatic escaping in HTML text contexts, context-specific encoding where appropriate, safe DOM sinks such as textContent for ordinary elements and maintained HTML sanitizers for deliberately allowed rich content.

```python
from html import escape
display = escape("Research <draft> & review", quote=True)
```

The returned text contains escaped HTML syntax. It is appropriate for plain HTML text, not a universal encoding for JavaScript, CSS or URL schemes. Use textContent with raw data rather than pre-encoding it for a plain DOM text node. Treat Content Security Policy as defense in depth, not an alternative to safe rendering. HttpOnly may reduce cookie access via script but cannot prevent all actions an unwanted script could cause as a user.

The offline HTML classroom displays a harmless markup-like string as literal text without interpreting it. No active script payloads, collection of credentials or browser exploitation. See [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html).

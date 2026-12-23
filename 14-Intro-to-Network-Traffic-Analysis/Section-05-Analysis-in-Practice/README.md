# Section 05 classroom — Analysis in Practice

[Module index](../README.md) | [Core lesson](../05-Analysis-in-Practice.md)

Original optional English-only resources. No live capture or external systems required.

1. [Descriptive analysis and scope](01-Descriptive-Analysis.md)
2. [Diagnostic analysis: collection and filtering](02-Diagnostic-Capture-and-Filters.md)
3. [HTTP and FTP transfer evidence](03-HTTP-FTP-Transfer-Evidence.md)
4. [Predictive analysis and behavioral patterns](04-Predictive-Analysis-and-Patterns.md)
5. [Evidence notes, correlation and reporting](05-Evidence-Notes-and-Reporting.md)
6. [Prescriptive analysis and incident response](06-Prescriptive-Analysis-and-Response.md)
7. [Environment, sensor placement and persistence](07-Visibility-and-Analysis-Approach.md)
8. [Tool correlation, peer review and iterative investigation](08-Tool-Correlation-and-Case-Review.md)

## Resources

- [Command reference](Command-Reference.md)
- [Eight-panel visual atlas](Analysis-in-Practice-Atlas.svg)
- [Offline interactive classroom](Analysis-in-Practice-Interactive.html) (download raw HTML and open locally)
- [Fictional dataset](case.csv) and [analysis script](analyze_case.py)

![Analysis workflow](Analysis-in-Practice-Atlas.svg)

## Optional offline lab

Download raw case.csv and analyze_case.py into the same private folder. Use Python 3.11+; no installation beyond Python and no packages or network access. Run `python3 analyze_case.py case.csv` in WSL or `python analyze_case.py case.csv` in PowerShell. Expected: one GET-only event, one HTTP response observed, one FTP completion reply, and gaps 300, 302, 299 seconds (mean 300.33). These fictional log rows cannot prove bytes arrived or processes ran. Validate by reading the rows and calculating intervals independently. Try an invalid timestamp in a copy and confirm rejection. Delete disposable copies only.

## Additional worked practice and assessment

- [Worked examples, in separate topic folders](Extra-Examples/README.md)
- [Original practice exam](Review-and-Exam/Exam.md)
- [Explained model answers and reasoning](Review-and-Exam/Answer-Key.md)

Optional, original material; no HTB XP or platform completion is implied.

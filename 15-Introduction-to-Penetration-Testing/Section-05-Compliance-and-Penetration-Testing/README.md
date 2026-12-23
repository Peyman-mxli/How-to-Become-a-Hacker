# Section 05 expanded classroom — Compliance and Penetration Testing

[Numbered lesson](../05-Compliance-and-Penetration-Testing.md) | [Module index](../README.md)

## Technical guides

- [Applicability, policy and legal status](Technical-Guides/01-Applicability-and-Legal-Status.md)
- [PCI DSS payment-environment testing](Technical-Guides/02-PCI-DSS.md)
- [HIPAA, FTC Safeguards Rule and SOC 2](Technical-Guides/03-US-Health-Finance-and-SOC2.md)
- [GDPR, NIS2 and technical measures](Technical-Guides/04-European-Union.md)
- [United Kingdom, India and Brazil](Technical-Guides/05-UK-India-Brazil.md)
- [Compliance-led scoping and risk](Technical-Guides/06-Scoping-Risk-and-Authorization.md)
- [Compliance reporting, evidence and attestation](Technical-Guides/07-Reporting-and-Attestation.md)
- [GRC, testing calendars and sustainable assurance](Technical-Guides/08-GRC-Calendar-and-Continuous-Compliance.md)

## Visual resources

![Eight-panel compliance diagram](Visuals/compliance.svg)

[Offline interactive classroom](Visuals/classroom.html) includes framework map, calendar status and evidence claim views. Download/open locally to run; GitHub source preview may not execute HTML.

## Learning resources

- [Command reference](Command-Reference.md)
- [Evidence worksheet](Evidence-Worksheet.md)
- [Seven original worked examples](Extra-Examples/README.md)
- [Three deep dives](Deep-Dives/README.md)
- [Practice exam](Review-and-Exam/Practice-Exam.md) and [explained solutions](Review-and-Exam/Explained-Solutions.md)
- [Python calendar analyzer](Tools/analyze_calendar.py) and [synthetic CSV](Tools/mock-calendar.csv)

## Optional fictional calendar walkthrough

Run from this folder if Python 3 is already available:

```bash
python3 Tools/analyze_calendar.py Tools/mock-calendar.csv --as-of 2026-12-23
```

Expected output:

```text
As of: 2026-12-23; planned records: 7
verified_on_time: 1
verified_late: 1
overdue: 1
due_today: 1
upcoming: 1
unresolved: 1
excluded: 1
Calendar classification only; not a compliance determination.
```

The fixture illustrates owner-approved fictional dates, verified cases with dummy evidence, open cases, unknown applicability and an excluded dependency. The analyzer is read-only; it neither decides applicability nor calculates actual legal deadlines. Compare expected results with your own run only if desired. Never submit real regulated data. See the [lesson references](../05-Compliance-and-Penetration-Testing.md#primary-references) for editions and caveats.

No HTB assessment question or mandatory practical. 10 available section XP, not verified earned. No real testing, actual compliance conclusion, project modifications, installation or paid services.

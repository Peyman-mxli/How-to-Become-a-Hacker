# Section 11/21 — Methodologies & Frameworks

[Module index](README.md) | [Expanded classroom](Section-11-Methodologies-and-Frameworks/README.md)

## Learning objectives

Distinguish a process methodology from a specialized test catalog or adversary-behavior knowledge base. Compare PTES, NIST SP 800-115, OWASP WSTG and MITRE ATT&CK. Select a hybrid approach based on engagement purpose, knowledge level, scope and risk. Build a personal method that adapts through evidence, feedback and version control.

| Reference | Role | Limitation |
|---|---|---|
| PTES | Seven named engagement activities | Not every stage has equal depth or separate authorization for every technique |
| NIST SP 800-115 | Technical security assessment guidance, planning/execution/post-execution | 2008 guide, not only pentesting; not a compliance certificate |
| OWASP WSTG | Versioned web security testing scenarios | More than the four initial categories; technology and version matter |
| MITRE ATT&CK | Adversary behavior taxonomy and threat-informed defensive assessment | Not a linear test plan or exhaustive checklist |

PTES includes pre-engagement, intelligence gathering, threat modeling, vulnerability analysis, controlled validation, post-exploitation analysis and reporting (see the exact names in the PTES guide). WSTG also covers authorization, sessions, inputs, errors, crypto, business logic, client-side testing and API testing. ATT&CK captures tactics, techniques, sub-techniques and procedures; it is not a CVE catalog or universal coverage requirement. Combining references can improve relevance but cannot guarantee discovery of every weakness. The actual signed scope and method restrictions always govern.

## Personal learning method

Choose a backbone, practice structured note-taking and reasoning, document verified approaches, test scripts against realistic benign inputs, maintain tailored checklists, and revise the method as experience and references evolve. Keep track of source versions, outcome evidence, limitations and remediation. Protect private records and restricted Academy content. The provided template is a proposed working method, not a completed engagement record.

## Assessment status

No assessment question or mandatory laboratory exercise appears in the complete supplied page. Section XP, earned XP and platform progression are not evidenced. Optional materials are fictional offline activities.

## Free references and limitations

- [PTES documentation fork](https://pentest-standard.readthedocs.io/en/master/) (explicitly unofficial), [INTERCERT phase overview](https://www.intercert.com/blogs/penetration-testing-execution-standard-ptes); original [PTES site](http://www.pentest-standard.org/index.php/Main_Page) was inaccessible at review time. No version-current claim beyond verified phase terminology.
- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final), September 2008; official landing page and indexed planning/execution excerpt checked.
- [OWASP WSTG project](https://owasp.org/www-project-web-security-testing-guide/), [versioned v4.2 categories](https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/), [API Testing v4.2](https://wstg.owasp.org/v42/4-Web_Application_Security_Testing/12-API_Testing/). Pin a version; project identifies v5.0 as development at time checked.
- [MITRE ATT&CK Get Started](https://attack.mitre.org/resources/), [Enterprise introduction](https://attack.mitre.org/resources/enterprise-introduction/) and [T1078 Valid Accounts](https://attack.mitre.org/techniques/T1078/) for taxonomy and defensive relevance.

Sources checked December 23, 2026. All learning scenarios, templates and metrics here are original and fictional. No paid tools, live testing, operational adversary execution, actual project changes or legal compliance determinations.

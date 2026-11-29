# 13 — Starting Out

Independent educational notes based on the supplied HTB Academy Getting Started Section 13/23. No mandatory question, flag, installation or lab in this section. Resource descriptions reflect the supplied lesson; current access, pricing and availability have not been independently checked.

![Learning and practice atlas](Assets/13-Starting-Out.svg)

[Offline learning-path selector](Assets/13-Starting-Out-Interactive.html) — download and open locally.

## 1. Guided and exploratory learning

Guided learning supplies a structured sequence of theory, examples, exercises and checkpoints. HTB Academy follows this model, often culminating in a multi-step skills assessment connecting individual concepts to a scenario. It builds a foundation, explains why methods work and reveals gaps in knowledge.

Exploratory learning provides an authorized challenge with limited instructions. HTB Labs follows this approach: investigate the environment, form hypotheses, document evidence, revise assumptions and reflect. Its value is not merely obtaining the result but developing independent reasoning and a repeatable methodology.

| Feature | Guided | Exploratory |
|---|---|---|
| Structure | Predefined lessons | Independent investigation |
| Instructions | Provided | Limited |
| Knowledge | Build foundations | Apply foundations |
| Primary skill | Understanding | Problem-solving |
| Example | HTB Academy | HTB Machines |

Combine the two: study one concept, reproduce a harmless example, attempt an authorized challenge, review the reasoning and write original notes. A walkthrough can provide a second perspective, not substitute for understanding. Distinguish a published answer from one's own verified result.

## 2. HTB challenge categories and environments

| Category | Focus |
|---|---|
| Web | Application security |
| Cryptography | Mathematical and cryptographic weaknesses |
| Steganography | Hidden information within media |
| Reverse engineering | Understanding compiled software |
| Pwn | Binary exploitation and memory security |
| Forensics | Evidence and incident investigation |
| OSINT | Open-source intelligence |
| Mobile | Mobile applications |
| Hardware | Devices and embedded systems |
| Active Directory (related specialization) | Enterprise Windows identity and access |

The source describes individual machines, one-off challenges, Endgames (small multi-system labs), Fortresses (machines containing multiple challenges), and Pro Labs (simulated enterprise networks). Active challenges are intended for independent black-box learning; retired content can have official or community walkthroughs. Product names and subscription arrangements reflect the supplied lesson, not a verified current offer. Follow publication rules and explicit authorization. [HTB publication guidelines](https://help.hackthebox.com/en/articles/5188925-streaming-writeups-walkthrough-guidelines).

## 3. Vulnerable applications and machines

| Resource | Technology and study goal |
|---|---|
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | Node.js, Express and Angular; modern web application security and OWASP Top Ten |
| [Metasploitable 2](https://docs.rapid7.com/metasploit/metasploitable-2-exploitability-guide/) | Deliberately vulnerable Linux VM; network services and security assessment concepts |
| [Metasploitable 3](https://github.com/rapid7/metasploitable3) | VM-building project; the supplied lesson highlights its Windows target and [vulnerability catalog](https://github.com/rapid7/metasploitable3/wiki/Vulnerabilities) |
| [DVWA](https://github.com/digininja/DVWA) | PHP/MySQL vulnerable web application with different difficulty levels |

Keep vulnerable software on isolated lab networks, never expose it publicly, use disposable test data and snapshots, and stop it after use. No deployment required here. [OWASP Top Ten](https://owasp.org/www-project-top-ten).

## 4. Video channels

| Channel | Focus according to supplied lesson |
|---|---|
| [IppSec](https://www.youtube.com/channel/UCa6eh7gCkpPo5XXUDfygQQA) | Retired HTB machines and technical methodology |
| [VbScrub](https://www.youtube.com/channel/UCpoyhjwNIWZmsiKNKpsMAQQ) | HTB and Active Directory |
| [STÖK](https://www.youtube.com/channel/UCQN2DsjnYH60SFBIA6IkNwg) | Web security and bug bounty |
| [LiveOverflow](https://www.youtube.com/channel/UClcE-kVhqyiHCcjYwcpfj9w) | Broad technical security topics |

IppSec playlists: [Easy Linux boxes](https://www.youtube.com/playlist?list=PLidcsTyj9JXJfpkDrttTdk1MNT6CDwVZF), [Easy Windows boxes](https://www.youtube.com/playlist?list=PLidcsTyj9JXL4Jv6u9qi8TcUgsNoKKHNn). Read or watch with a question in mind; compare approaches and note what evidence supports each conclusion.

## 5. Blogs and tutorials

[0xdf hacks stuff](https://0xdf.gitlab.io/) covers retired machines, CTFs, malware analysis and techniques; the lesson highlights its Beyond Root discussions. Compare several independent accounts, check dates and versions, and distinguish facts from assumptions. Bug bounty write-ups and public vulnerability reports can teach root cause, impact, remediation and clear reporting.

[Under The Wire](https://underthewire.tech/wargames) offers Windows PowerShell wargames; [OverTheWire](https://overthewire.org/wargames/) focuses on Linux command-line skills. For a beginner, [Bandit](https://overthewire.org/wargames/bandit/) is an additional Linux resource. Practice only in the provided environment. No account or connection performed.

## 6. HTB Starting Point and Tracks

[Starting Point](https://app.hackthebox.com/starting-point) introduces VPN connectivity, enumeration and the overall lab assessment lifecycle. [Tracks](https://app.hackthebox.com/tracks) organize machines and challenges by a common learning goal, combining structured progression with exploratory practice. Check the current access tier before launching; paid content is optional for this lesson.

## 7. Beginner-friendly machines and challenges

| Machine | Source resource |
|---|---|
| Lame | [Machine 1](https://app.hackthebox.com/machines/1) |
| Blue | [Machine 51](https://app.hackthebox.com/machines/51) |
| Nibbles | [Machine 121](https://app.hackthebox.com/machines/121) |
| Shocker | [Machine 108](https://app.hackthebox.com/machines/108) |
| Jerry | [Machine 144](https://app.hackthebox.com/machines/144) |

| Challenge | Source resource |
|---|---|
| Find The Easy Pass | [Challenge 5](https://app.hackthebox.com/challenges/5) |
| Weak RSA | [Challenge 6](https://app.hackthebox.com/challenges/6) |
| You know 0xDiablos | [Challenge 106](https://app.hackthebox.com/challenges/106) |

These are course recommendations, not confirmed current free-access offers. Do not purchase access solely for this section.

## 8. Dante Pro Lab

[Dante](https://app.hackthebox.com/prolabs/overview/dante) is described by the lesson as a beginner-oriented multi-host enterprise simulation relative to other Pro Labs. It assumes prior networking, web and assessment methodology experience. The course calls it the most beginner-friendly at the time of writing; that relative ranking is not independently verified today. Treat it as a future optional milestone rather than a requirement or purchase recommendation.

## 9. Free-first learning roadmap and portfolio

The learner's existing Windows 11, Ubuntu WSL2, Docker and VS Code environment is adequate for the current theory. Recommended study order: finish Getting Started; reinforce Linux, HTTP, networking and scripting; practice available free guided challenges; review findings, remediation and lessons learned; publish original permitted notes. For UniTrack and ProTrack-MX apply web security lessons to authorization, dependency review, input validation, upload security and audit logs on owned test environments. Do not change production systems as part of a practice exercise.

Example independent learning record: Topic = HTTP status codes; predicted result = successful request returns 200; evidence = response from an owned local demo; interpretation = response received, not proof of secure authorization; next action = test expected access policy; publication = sanitized notes only. No actual test performed.

[Resource directory](Guides/Cybersecurity-Beginner-Resources.md) · [Study roadmap](Guides/Guided-and-Exploratory-Learning.md) · [Isolated practice environments](Guides/Isolated-Cybersecurity-Practice.md)

## Questions and Answers

No mandatory questions, flags or practical homework appear in Section 13. No installation, purchase, lab launch or account changes are required. Study notes completed; platform completion not independently verified. Original diagrams and offline interactive views created; browser rendering and interaction not independently tested. Next: Mark Complete & Next and supply Section 14.

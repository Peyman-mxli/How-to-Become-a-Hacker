# Assessment Knowledge and Secret Management

[Lesson](../02-Organization.md)

## Design principles

Start small: OS-first directories, consistent names, approved access controls, evidence IDs and predictable handoffs. Separate reusable public learning material from client-specific data. A label does not enforce access; use actual permissions, encryption, backups and retention policies.

| Classification | Example | Storage |
|---|---|---|
| Public | Original notes, official links, synthetic examples | Reviewed public portfolio |
| Internal | Team process, draft plans | Approved team workspace |
| Confidential | Customer identifiers, raw evidence | Restricted engagement storage |
| Secret | Passwords, tokens, private keys, recovery codes | Approved vault; never ordinary notes or Git |

A record should include evidence ID, timestamp/timezone, authorized source, owner, acquisition method, storage reference, digest and associated finding. Raw evidence and analytical copies serve different purposes; preserve originals and redact derivatives. Retention policy and minimization take precedence over collecting everything.

## Optional lab A — Build a synthetic catalog

No real customer data, browser account or service required. In a scratch document, add a category, source, version, owner, review date and classification for:
- Microsoft PowerShell documentation (public)
- GNU Bash manual (public)
- Fictional customer note (confidential)
- Fictional vault record identifier (secret reference, never its value)

Expected: four records, only two suitable for public synchronization. Inspect any bookmark export for tokens, sensitive paths and private names. Do not publish the scratch file unless sanitized. Remove it according to policy.

## Password management

A manager can generate independent random passwords and fill login fields. Vault encryption protects stored contents under the product's design, but endpoint compromise, weak authentication or insecure export can defeat protection. Review trusted software, secure updates, master passphrase, MFA, recovery and access sharing. Keep recovery material in approved secure storage. Reused passwords allow compromise of one service to affect another. Do not use leaked secrets to access anything.

### Optional lab B — Analyze fictional credential reuse

Imagine three applications share one secret; a fourth uses a unique secret. No actual passwords or login attempts. If the shared secret leaks, all three affected applications need containment and rotation under policy. The fourth is not directly affected by reuse, though broader compromise must still be investigated. MFA helps reduce risk but cannot replace uniqueness and secure recovery. More punctuation in a reused password does not prevent reuse. A leaked secret in Git history needs prompt revocation or rotation, not merely deletion from the latest commit.

The lesson lists 1Password, LastPass, Keeper, Bitwarden and Proton Pass; no comparative security audit or account setup. Proton's current free tier is confirmed, but review feature restrictions.

## Update inventory

| Field | Example | Why |
|---|---|---|
| Purpose | Markdown editor | Avoid redundant tools |
| Platform and version | Record actual value | Reproduce behavior |
| Source | Official release/repository | Establish provenance |
| Dependencies | Runtime, OS, libraries | Avoid incompatibility |
| License | Verified terms | Respect rights |
| Validation | Benign smoke test | Establish expected behavior |
| Update owner/date | Assigned reviewer | Track maintenance |
| Rollback | Tested backup | Recover from failure |

Review release notes, verify source, test separately, record changes and retain rollback. Idempotent automation should not duplicate or overwrite unrelated files on repeat execution. Separate configuration from secrets. Do not assume Python portability where OS APIs differ. Keep Bash and PowerShell environment checks explicit.

## Reporting and review

A finding describes authorized asset, conditions, evidence, impact, uncertainty, remediation and verification. Notion, Anytype, Obsidian, Xmind, Foam, Ghostwriter and PwnDoc are optional resources; use approved local notes where sufficient. A screenshot is not a substitute for evidence context.

1. Why separate notes from results? Hypotheses are not observations.
2. Why use shared conventions? Other team members can locate evidence and continue work.
3. Why not sync confidential bookmarks? URLs and titles may contain private information.
4. Why do unique passwords matter? A leak need not compromise unrelated credentials.
5. Does a digest prove a screenshot is true? No; it establishes bytes relative to trusted reference, not authenticity of the observation.

## References
Checked December 11, 2026: [Mozilla Sync](https://support.mozilla.org/en-US/kb/sync), [Sync data selection](https://support.mozilla.org/en-US/kb/how-do-i-choose-what-information-sync-firefox), [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [Proton Pass](https://proton.me/pass), [Proton plans](https://proton.me/pass/pricing), [Start-Transcript 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.host/start-transcript?view=powershell-5.1), [PowerShell redirection](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection), [Out-File](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/out-file), [util-linux script](https://man7.org/linux/man-pages/man1/script.1.html), [tmux](https://github.com/tmux/tmux/wiki/Getting-Started), [Peek deprecation](https://github.com/phw/peek), [GitHub secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning).
Further reading: [Bash manual](https://www.gnu.org/software/bash/manual/), [GNU coreutils](https://www.gnu.org/software/coreutils/manual/). Direct retrieval of the Bash prompt and GNU tee HTML subsections failed; general syntax explanations are not independent tests of those pages.

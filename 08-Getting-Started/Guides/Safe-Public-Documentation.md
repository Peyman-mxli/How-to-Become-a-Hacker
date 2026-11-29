# Safe public documentation

[Lesson](../03-Staying-Organized.md). Approved private local storage for client records, raw evidence/scans/logs, passwords, tokens, private keys, VPN files and sensitive screenshots. Public GitHub: original explanations, diagrams, fictional examples, empty templates and public references. Follow HTB rules, contract, data protection and retention. Even a private repository or cloud backup may be outside approved scope; no unapproved sync. Redact actual content and metadata in a separate derivative; check filename, image layers, comments, logs, hidden content and surrounding context. Reversible overlay is not reliable redaction.

```gitignore
# Sensitive local configuration
.env
.env.*
*.ovpn
*.key
*.pem
*.p12

# Private assessment information
/private/
/client-data/
/evidence/raw/
/credentials/
/scans/raw/
/logs/raw/
```

Example only, not installed in repository. .gitignore prevents some untracked files from being added by ordinary Git operations, not encryption; nested path patterns and already tracked files require attention. Keep sensitive data outside public repo rather than relying on patterns. Review `git status`, `git diff --cached` before commit. If accidental exposure: revoke/rotate affected secret, notify authorized owner, follow incident/history-remediation instructions; history removal alone cannot undo disclosure. See [Git ignore](https://git-scm.com/docs/gitignore) and [GitHub sensitive data guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

Classification: VPN config/private credentials/private student screenshot -> private; generic template/original CIA diagram -> public after review; restricted assessment answers -> do not publish absent permission. No real evidence or secret stored. [Offline reference](../Assets/03-Staying-Organized-Interactive.html). For UniTrack and ProTrack-MX use synthetic data, not real student data; sanitize logs and screenshot metadata. No local config changed.
# Posting — terminal API client
Posting provides TUI request editor, collection browser, response viewer and keyboard controls. Current v3 is standalone Go binary; v2 is Python/pipx. Source sudo apt install pipx -y; pipx install posting is legacy generation. Do not assume upgrading pipx package gives v3. Use official v3 release matching OS/architecture, verify provenance and put executable on PATH, or go install github.com/darrenburns/posting/v3/cmd/posting@latest if Go already available. Pin reviewed version for repeatable installs. Check posting --version and posting --help.
```bash
mkdir myrequests && cd myrequests
posting --collection .
```
Use unique directory; && runs cd only if mkdir succeeds. Explicit collection path avoids relying on default. Verify installed flags. F1 lists v3 shortcuts; Ctrl+G searches collection. Use footer/key help for send/save/focus. Create GET /health and POST /items against fixture full URLs; add headers/body in TUI, send, inspect status/JSON and save sanitized request. Source JSONPlaceholder POST may simulate creation rather than persist it; CVE API example retrieves metadata, not proof of vulnerability or exploitation. Public endpoints not checked live. Posting v3 does not execute old v2 Python request scripts; review migration docs. Do not commit tokens in collection files. Troubleshoot PATH, terminal size, Python compatibility for v2 and incorrect collection path. Remove only installed binary or pipx package by chosen method.
References https://posting.sh/guide/ ; https://posting.sh/guide/migrating/

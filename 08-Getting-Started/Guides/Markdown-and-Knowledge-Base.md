# Markdown and knowledge management

[Lesson](../03-Staying-Organized.md). Markdown plain text is portable and readable, renders formatted HTML/README views. Use headings, bold, italic, inline code, fenced language-tagged code, tables, links, image alt text and task checklists. Syntax and rendering example:
```markdown
# Assessment Notes

## Scope

Authorized lab only.

**Status:** In progress

- [x] Prepare workspace
- [ ] Review evidence

`pwd`
```

VS Code built-in preview Ctrl+Shift+V or Ctrl+K then V. [Official docs](https://code.visualstudio.com/docs/languages/markdown) and [GitHub syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax). No installation needed. If image not rendering, verify relative path, case, extension and alt text; if code misrenders, check paired fences. Use independent original notes, not copied course text.

HTB alternatives: [CherryTree](https://www.giuspen.com/cherrytree/) hierarchical notes; [VS Code](https://code.visualstudio.com/) editor; [Evernote](https://evernote.com/) notes; [Notion](https://www.notion.so/) wiki/database; [GitBook](https://www.gitbook.com/) documentation; [Sublime Text](https://www.sublimetext.com/) editor; [Notepad++](https://notepad-plus-plus.org/downloads/) Windows text editor. Pricing/licensing varies; no extra accounts or installs. Local private workspace for real engagements, no unauthorized cloud sync/extension transmissions; GitHub only public sanitized original education.

Knowledge base categories Linux, Windows, Networking, Web Security, Cryptography, Tools, Cheat Sheets, Checklists, Report Templates, Findings Library and lessons learned. Each command reference: objective, authorized context, command, parameters, tool version, prerequisites, expected output, observed result separately, failure modes, risks and mitigations. Example ls -la: -l long listing, -a hidden entries. pwd/current directory; find . -type f regular files; Get-Location, Get-ChildItem -Force Windows equivalents; git status and git diff --cached review. HTB module cheat sheet for personal use subject to publication rules. Capture reusable setup procedures and safe references; avoid restricted or client-specific payloads in public materials. Keep original numbered module hierarchy. Use this method for project technical docs and upcoming Nibbles notes.
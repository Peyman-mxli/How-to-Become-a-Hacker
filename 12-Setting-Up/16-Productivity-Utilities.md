# 16 — Productivity Utilities

Module 12 | Section 16/22 | December 13, 2026

[Module index](README.md) · [FZF](Guides/FZF-Interactive-Search-and-Previews.md) · [Eza](Guides/Eza-Listings-and-Aliases.md) · [Bat](Guides/Bat-File-Viewing.md) · [Btop](Guides/Btop-System-Monitoring.md) · [Commands](Tools/16-Productivity-Commands.md) · [Visual atlas](Assets/16-Productivity-Utilities.svg) · [Offline tools](Assets/16-Productivity-Utilities-Interactive.html)

## Objectives
Select items interactively, inspect directory contents, read syntax-highlighted files and monitor system resource use. Four complementary terminal utilities: fzf, eza, bat and btop. Preserve standard commands for scripts and recovery.

## FZF
A general-purpose fuzzy selector accepts candidate lines (or NUL-delimited records with supported options). Matching characters need not be contiguous. Unlike find, fzf does not replace filesystem predicates; combine find with fzf. Source clones shallow upstream repository into ~/.fzf, runs ~/.fzf/install, enables completion/keybindings and startup updates, then reloads ~/.zshrc. The installer downloads executable code and changes shell configuration; inspect and preserve existing config before approved use. Source fzf 0.61.3 is historical. Ubuntu Noble archive currently lists 0.44.1; the source --style full was introduced in 0.58, so the stock version is insufficient for that exact alias. Check actual installed version and help. The source alias ff uses --style full, --preview 'fzf-preview.sh {}' and --bind 'focus:transform-header:file --brief {}'. The helper must be present on PATH and its executable dependencies available; it is not a guaranteed package-installed executable. file --brief describes file type; {} expands selection. Use a simpler compatible preview on known text files; see guide.

## Eza
Human-oriented enhanced ls-like listings with metadata, Git status, optional icons/hyperlinks and tree. Source sudo apt install eza -y then defines eight aliases: ls, l, ll, llm, la, lx, lt, tree. All exact aliases and flags analyzed in guide. eza_params is not defined in supplied excerpt; do not assume its values. Source uses a scalar expansion whose argument splitting differs in Bash and Zsh. Prefer explicit arguments or correctly expanded Zsh array. Combined -lbhHigUmuSa requests several time columns/options; check installed version for behavior, and use explicit --time for predictable single timestamp. -@ adds extended attributes. --git-ignore hides ignored files, not an access control. Nerd Font is optional and must be configured in terminal. Eza output differs from ls; do not replace system binaries or rely on formatted listing for automation.

## Bat
Source sudo apt install bat. Syntax-highlighted text viewer with line numbers, paging, themes and Git diff markers where supported. Ubuntu/Debian may install executable batcat; check actual binary. Keep cat for raw byte streams and script semantics; bat --plain --paging=never provides a useful text-oriented mode. Do not display secret files or binary data indiscriminately. See guide.

## Btop
Source sudo apt install btop -y. Interactive CPU, memory, disks, network and process monitor. Does not inherently diagnose causes; observe trends and correlate with workload. WSL shows Linux guest metrics, not complete Windows host activity; devices, sensors and GPU visibility vary. Use ordinary user and read-only observation; do not signal processes or elevate privileges for this lesson.

## Status
No mandatory question or graded task; XP not visible. No actual install, shell modification, process termination or runtime test. All supplementary practice is optional and in GitHub. Section 11 answer acceptance remains unverified. Next actual Section 17/22.
## References — reviewed December 13, 2026
- [FZF upstream](https://github.com/junegunn/fzf), [0.58 style feature](https://junegunn.github.io/fzf/releases/0.58.0/), [preview helper](https://github.com/junegunn/fzf/blob/master/bin/fzf-preview.sh)
- [Ubuntu Noble FZF](https://packages.ubuntu.com/noble/fzf), [Ubuntu utilities](https://packages.ubuntu.com/noble/utils/)
- [Eza manual](https://github.com/eza-community/eza/blob/main/man/eza.1.md), [Ubuntu Eza manual](https://manpages.ubuntu.com/manpages/noble/man1/eza.1.html), [Eza colors](https://github.com/eza-community/eza/blob/main/man/eza_colors.5.md)
- [Bat](https://github.com/sharkdp/bat), [Btop](https://github.com/aristocratos/btop)

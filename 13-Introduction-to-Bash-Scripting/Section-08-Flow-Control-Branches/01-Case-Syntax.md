# Chapter 1 — Case syntax and if
case compares an expanded word to patterns top to bottom. A normal ;; clause executes at most once; unmatched case status is 0. if instead evaluates arbitrary command statuses and is suited to numeric thresholds and file predicates.
```bash
mode=summary
case "$mode" in
    summary) printf 'Summary\n' ;;
    details) printf 'Details\n' ;;
    *) printf 'Unknown mode\n' ;;
esac
```
Expected Summary. case keyword introduces word, in opens clauses, ) separates pattern from commands, ;; ends branch, esac closes. Use single/double quotes around literal patterns with spaces or special characters. A branch can contain multiple commands or a function call. No need to add break after ;;. A case may match strings that contain nonnumeric text; not a substitute for integer validation. For a threshold use `if ((value>10)); then ...; fi` after validation. Bash case supports shell patterns, unlike an exact-match-only description in the source.
[GNU conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)

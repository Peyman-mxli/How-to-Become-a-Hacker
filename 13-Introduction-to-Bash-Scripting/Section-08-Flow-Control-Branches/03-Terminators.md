# Chapter 3 — Terminators and status
;; finishes the case after first match. ;& executes following body without testing pattern. ;;& evaluates following patterns and runs matching bodies. Bash 4+ supports the latter two; do not use in portable sh scripts. Compare:
```bash
case demo in d*) printf 'first\n' ;; *o) printf 'second\n' ;; esac
case demo in d*) printf 'first\n' ;& nomatch) printf 'forced\n' ;; esac
case demo in d*) printf 'first\n' ;;& nomatch) printf 'not run\n' ;; *o) printf 'matched\n' ;; esac
```
Expected first; first/forced; first/matched. Distinguish fallthrough from retesting. For action menus use ;; and explicitly chain desired functions.
```bash
case absent in known) false ;; esac
printf 'unmatched=%s\n' "$?"
case known in known) false ;; esac
printf 'matched failure=%s\n' "$?"
```
Expected unmatched=0, matched failure=1. Capture status before a subsequent print. A clause's last command status can mask prior failure. Use `action_a && action_b` for dependency and explicit return when needed.
[GNU case semantics](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)

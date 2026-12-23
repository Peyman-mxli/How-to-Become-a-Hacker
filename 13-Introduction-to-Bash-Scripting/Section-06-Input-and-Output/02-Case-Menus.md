# Chapter 2 — Menu dispatch
case is shell pattern matching, not arbitrary evaluation. The word is compared to ordered patterns; first match executes its branch with ;; termination, esac closes. Unquoted * matches anything, quoted "*" matches literal star. | within a pattern list means alternatives, not a pipeline. Case does not need an explicit default syntactically; unknown input may return success without doing work, so handle it.
```bash
if ! IFS= read -r -p 'Action (1, 2, q): ' choice; then exit 2; fi
case "$choice" in
    1) printf 'Show local summary\n' ;;
    2) printf 'Show local details\n' ;;
    q|Q) exit 0 ;;
    *) printf 'Invalid action\n' >&2; exit 2 ;;
esac
```
Inputs 1 and 2 print simulated action labels, q/Q exits, anything else fails. Option 3 from source runs A && B, which only runs B if A succeeds. Ensure A's status reflects real work and B's prerequisites hold. The source menu promises exit for other input but quotes wildcard; correct it as above. Never interpolate user input into eval or construct executable shell from free text. Fixed branches are readable, auditable and limit accidental invocation. For real assessments confirm authorization before any operation; displaying a menu is not itself permission enforcement.
[GNU case syntax](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)

# Chapter 4 — Boolean logic and execution status
Bash conditions are commands/constructs with status: 0 successful/true, 1 commonly false, other statuses can indicate errors. Capture $? immediately. A printed word true does not make a command true. `true` returns 0, `false` returns 1.

| A | B | A && B | A OR B | !A |
|---|---|---|---|---|
| true | true | true | true | false |
| true | false | false | true | false |
| false | true | false | true | true |
| false | false | false | false | true |

Inside [[ ]], ! negates predicates, && conjunction and || disjunction. Parenthesize compound expressions. Outside [[ ]], && and || connect whole commands and share precedence with left associativity; don't assume same grouping as inner expressions.
```bash
false && printf 'not run\n'
true || printf 'not run\n'
if true && false; then
    printf 'not run\n'
else
    printf 'combined condition failed\n'
fi
```
Expected only combined condition failed. This shows short-circuit and if branch selection. Avoid replacing if/else with `check && action || fallback` because failure of action can invoke fallback despite a passing check. Portable shell: `[ -e "$path" ] && [ -r "$path" ]`; Bash: `[[ -e "$path" && -r "$path" ]]`. Avoid legacy test -a/-o precedence ambiguity.
When reporting failures, send descriptive messages to stderr and choose documented status values. Do not equate every nonzero result with a security failure. Test false can be expected. Source status 2 for missing and 5 for fallback are specific to that script.
[GNU conditional constructs](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)

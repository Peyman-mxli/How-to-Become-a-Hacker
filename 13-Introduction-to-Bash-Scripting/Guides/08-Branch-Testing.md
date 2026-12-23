# Field guide — Branch coverage
Verify each case with a small test matrix: exact match, alternate spelling, wildcard, empty input, unexpected text, EOF, and dependency failure. In Bash, an unmatched case may return 0; test expected output and status together. For option 3 verify order and that details never runs if summary returns 7. For pattern overlap, test the more specific pattern before general. Test quoted "*" separately from unquoted fallback. Use controlled fixtures, no privileged commands. 
```bash
printf '3\n' | bash branches.sh --fail-summary
rc=$?
printf 'returned=%s\n' "$rc"
```
Expected Summary failed on stderr, returned=7 on stdout; no Local details. Status should be captured before logging. For portable syntax avoid ;& and ;;&; check with target shell's syntax parser. For Bash 4+ advanced examples, test no-match retesting distinctly from unconditional follow-through. These tests validate the demo, not real authorization or project deployment.
[GNU case syntax](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html)

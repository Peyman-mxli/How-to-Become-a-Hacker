# Field guide — Reusable function design
Treat each function as a small interface: document inputs, allowed values, output format, return codes and side effects. Prefer explicit positional arguments and local temporaries over shared globals. Validate the argument count and content separately; use quoted expansions and fixed commands. Avoid eval. Use a fixed printf format; send diagnostics to stderr. Keep network scope authorization independent of syntax and registration data. Source network_range reads shared state, performs repeated WHOIS requests, writes an append-only file, stores potentially large range expansions and can mask errors with final echo. In a local mock report, take a string label explicitly and return a validation status without touching production. Refactor repeated work and avoid combining collection, parsing, file writes and display in one function. Use arrays for multiple data items, bound resource usage and check status before dependent work. Test failures as well as successes. Ordinary direct calls share shell state; isolate deliberately if needed. No live network checks.
## References
- [GNU Bash shell functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
- [GNU Bash special parameters](https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html)
- [GNU Bash builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)
- [GNU Bash exit status](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html)
- [GNU Bash command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
- [GNU Bash reference manual](https://www.gnu.org/software/bash/manual/bash.html)

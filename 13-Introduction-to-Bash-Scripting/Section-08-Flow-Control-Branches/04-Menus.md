# Chapter 4 — Menus, input and authorization
Source CIDR menu uses echo -e, read -p and functions. -p prompt is shown for terminal input; guard read failure. In source, option 3 calls first function then second only on status 0; option 2 may depend on prior state, and quoted "*" isn't a wildcard. Use explicit quit and invalid branch.
```bash
if ! IFS= read -r -p 'Select (s/q): ' opt; then
    printf 'Input unavailable\n' >&2; exit 2
fi
case "$opt" in
    s) printf 'Local summary\n' ;;
    q) exit 0 ;;
    *) printf 'Invalid option\n' >&2; exit 2 ;;
esac
```
Read returns failure on EOF and can return partial input; fail closed. Empty line is successful read but invalid selection. Do not use eval or run free text as command. Define and validate scope separately before consequential actions; merely choosing a menu item never establishes permission. Use fixed functions and explicit statuses, no elevated privileges for practice. Test nonterminal input using printf pipeline. No actual network activity.
[GNU builtins](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)

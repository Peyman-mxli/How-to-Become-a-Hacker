# Chapter 3 — File types, metadata and permission checks
A path resolves to a filesystem object; existence is distinct from type and access. -e follows symlinks and succeeds if target exists; -L checks the link itself, including dangling links. -f selects regular files, -d directories; -s means nonzero size (not necessarily regular). -O compares effective UID, -G effective GID; supplementary group membership is not its test. -N compares modification time to access time; noatime/relatime can distort interpretation. -r/-w/-x evaluate current access, not merely owner mode bits. Directory x means search/traverse. Root and ACLs can produce different results from a regular user, and WSL mounts may differ.

```bash
path=${1-}
if [[ -L "$path" && ! -e "$path" ]]; then
    printf 'Dangling link\n'
elif [[ -f "$path" && -r "$path" ]]; then
    printf 'Readable regular file\n'
elif [[ -d "$path" ]]; then
    printf 'Directory\n'
else
    printf 'Other, absent, or inaccessible\n'
fi
```
This categorizes a local path without reading content or changing permissions. An inaccessible parent directory can also make -e false. Check actual I/O status; a preflight check cannot eliminate a time-of-check/time-of-use race. Avoid using file predicates as sole security controls. For privileged automation, safe file descriptors and trusted directories are preferable to repeatedly resolving untrusted paths. Use only your own local fixture.

Useful diagnostics: `ls -ld -- "$path"` lists object metadata without traversal; `stat -- "$path"` shows type, mode, IDs, timestamps. GNU -- ends options. Do not disclose secrets from configuration or log content. See [optional lab](05-Lab.md) to construct disposable test objects.
[GNU Bash conditional expressions](https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html)

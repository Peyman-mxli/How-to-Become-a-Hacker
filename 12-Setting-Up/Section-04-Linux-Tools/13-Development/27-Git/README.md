# Git — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
Distributed version control for recording revisions of files, comparing changes and collaborating. Git is the tool; GitHub hosts repositories and collaboration services. A repository contains objects, refs and working tree; staging selects changes for a commit.

## Internal operation
git add updates the index, commit records a snapshot of staged content, log displays ancestry. A clone creates a separate checkout with history; push publishes changes to configured remote. None of those actions should expose secrets.

## Individual installation
On an owned Debian-family training system only, inspect candidate, simulate, and install if needed:
```bash
apt-cache policy git
apt-get -s install git
sudo apt install git
git --version
```
policy reads metadata; -s simulates; sudo elevates for changes; final command checks installed version. Stop on unwanted changes; never mix distro repositories. No installation executed.

## Practical example
```bash
root=$(mktemp -d)
cd "$root" || exit 1
git init
git config --local user.name 'Training User'
git config --local user.email 'training@example.invalid'
printf '%s\n' 'Training note' > README.md
git add README.md
git commit -m 'Add synthetic note'
git status --short
git log -1 --oneline
```
mktemp creates new directory; init sets up repository; --local changes only this repo configuration; example.invalid is reserved; printf writes file; add stages; commit creates local revision; status should be empty; log shows hash and summary. No remote or push. Keep scratch repository or remove only verified directory using approved cleanup.

## Troubleshooting
If commit fails inspect identity/config and permissions. Never set global identity unnecessarily. Never commit keys, tokens or customer evidence. Removing a file from the newest commit does not purge its history.

## Review
Explain the tool's underlying model, what the commands change and how to verify completion. Record actual output only after execution. All expected results are illustrative.

## References
- [Project documentation](https://git-scm.com/docs)
- [Parrot package management](https://parrotsec.org/docs/configuration/parrot-software-management/)

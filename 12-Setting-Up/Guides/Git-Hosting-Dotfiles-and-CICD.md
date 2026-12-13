# Git hosting, dotfiles and CI/CD

[Lesson](../09-Server-Management.md) · [Git individual training chapter](../Section-04-Linux-Tools/13-Development/27-Git/README.md)

## Git versus hosting
Git stores distributed history: objects represent content, commits identify trees and parents, branches are movable references, tags label revisions, and remotes name another repository. Hosting adds authentication, access policy, code review, issue tracking, and possibly CI/CD. A local repository works without a remote. A private repository is not a password vault.

| Service | Purpose | Setup and maintenance |
|---|---|---|
| [GitHub](https://github.com/) | Hosted Git collaboration, pull requests and Actions | Existing hosted account suffices; Enterprise Server is a separate self-hosted product |
| [GitLab](https://docs.gitlab.com/) | Git collaboration and integrated CI/CD | Hosted or Self-Managed; review hardware and installation requirements |
| [Bitbucket](https://www.atlassian.com/software/bitbucket/guides/getting-started/overview) | Git hosting and team workflows | Cloud and self-managed Data Center are distinct products; verify lifecycle and licensing |
| [Gitea](https://docs.gitea.com/) | Self-hostable Git forge, review and automation | Official binary/package/container instructions; persistent storage, TLS and backups needed |
| [OneDev](https://onedev.io/) | Self-hostable Git collaboration and CI/CD | Review supported installation, runtime, storage and resource requirements |

Source marketplace shows Gitea and GitLab. Actual availability and image contents not checked; a preconfigured image still requires updates, secure access, backup and recovery. No new hosting service is needed.

## CI/CD, separately
Continuous integration integrates small changes frequently with automated builds/tests. Continuous delivery keeps a tested release deployable, often requiring approval. Continuous deployment automatically releases eligible passing changes. Branching and merging alone are not CI/CD. A pipeline should use least-privilege credentials, trusted dependencies and runners, restricted production environments, reviewed changes, and deployment approval where appropriate. A failed deployment may require application/data rollback in addition to code rollback. Do not expose secrets in pipeline output, artifacts or untrusted pull-request jobs.

## Optional lab H — local branch and rollback history
Use an isolated local repository, not the working portfolio:
```bash
root=$(mktemp -d) || exit 1
cd "$root" || exit 1
git init -b main
git config --local user.name "Training User"
git config --local user.email training@example.invalid
printf '%s\n' 'Training configuration v1' > note.txt
git add note.txt
git commit -m "Create synthetic note"
git switch -c feature/example
printf '%s\n' 'Training configuration v2' > note.txt
git add note.txt
git commit -m "Update synthetic note"
git switch main
git merge --no-ff feature/example -m "Merge reviewed example"
git log --oneline --graph --all
git status --short
```

Requires modern Git supporting init -b and switch. mktemp isolates practice; local identity applies only to scratch repo; add stages changes; commit records history; switch -c creates branch; merge --no-ff creates merge commit in this example; log shows graph, abbreviated hashes and all refs; status should be clean. No network, push or CI configured. To undo an ordinary commit on a shared branch, git revert generally creates a new inverse commit rather than rewriting history; merge reversions require choosing a mainline parent and careful review, so not executed here. No commands actually run.

## Optional lab I — dotfile review and CI design
Create a synthetic .gitconfig.example containing only a fictional user name, and a .gitignore listing .env and *.pem as illustrative patterns. Inspect git status --short and git diff --cached before any commit. Ignore rules do not protect previously tracked files, and do not guarantee every secret is excluded. Avoid copying whole home directory, ~/.ssh, shell history, cookies, production configs or personal paths. Use templates and a reviewed allowlist; never automatically replace real config files. If a secret enters history, rotate/revoke it before any coordinated history cleanup.
Write a paper pipeline: lint → unit tests → build → staging → reviewed release. Record branch rules, artifact provenance, credential scope, approvals, rollback owner and database migration compatibility. This is not a live pipeline. Existing hosted portfolio remains unchanged apart from lesson documentation.

## References
[Git manual](https://git-scm.com/docs) · [GitHub CD](https://docs.github.com/en/actions/get-started/continuous-deployment) · [GitLab requirements](https://docs.gitlab.com/install/requirements/) · [Gitea comparison](https://docs.gitea.com/installation/comparison/) · [OneDev](https://onedev.io/). Individual hosting plans, installation requirements and marketplace versions not fully audited. Examples authored, unexecuted.

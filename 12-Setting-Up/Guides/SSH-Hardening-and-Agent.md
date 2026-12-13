# SSH hardening, agent lifecycle and client aliases

[Lesson](../09-Server-Management.md) · [Previous SSH key guide](SSH-Key-Authentication-and-Host-Trust.md)

## Server options, one by one
| Directive | Meaning | Important limitation |
|---|---|---|
| PermitRootLogin no | Deny direct root SSH login | Does not remove root privilege locally |
| PubkeyAuthentication yes | Enable public key authentication | Other methods may remain enabled |
| PasswordAuthentication no | Disable SSH password method | Keyboard-interactive may still prompt |
| KbdInteractiveAuthentication no | Disable keyboard-interactive method | Do not use if approved MFA depends on it |
| AuthenticationMethods publickey | Require successful public key method | Policy may instead require multiple factors |
| X11Forwarding no | Disable X11 display forwarding | Other forwarding types are independent |
| Port 4444 | Example listener port | Firewall, service/socket activation and client must agree |
| AllowUsers trainingadmin | Limit SSH logins to named account | Can lock out every other account |
| AllowAgentForwarding no | Restrict agent forwarding | Doesn't replace endpoint protection |

Source command vim /etc/ssh/sshd_config may lack write permissions as ordinary user; use reviewed admin workflow such as sudoedit on an owned server, not on the current learner host. Config includes and Match blocks can alter effective options. On Ubuntu/Debian the service may be ssh.service; socket activation may control port binding. Never apply all settings without confirming actual unit behavior.

## Optional lab A — paper-only hardening change plan
1. Document owner, current access, host fingerprint, admin account, approved allowed sources and recovery console. Back up config and record existing firewall rules securely.
2. Confirm non-root account's key login and sudo in a separate terminal; preserve current session. Plan effective settings including MFA requirements. Keep old access path available while testing.
3. Inspect on an already-owned approved server only: sudo sshd -t checks syntax and key sanity; sudo sshd -T prints effective global options; use -C with actual user/host/address to evaluate Match conditions; systemctl status ssh.service ssh.socket checks unit state where applicable; ss -lnt inspects actual local listeners.
4. Review provider and guest firewall, service/socket unit, then apply configuration using distro-specific reload/restart procedure. Source sudo service ssh restart is a service restart, not a validation command. No change attempted here.
5. Test separate new session with verified host key, whoami, id and sudo -l. If new access fails, use old session/console to restore backed-up config and prior firewall route. Retire old access only after success. Never disable MFA, host verification or all recovery access merely to follow lesson.

## Optional lab B — disposable client agent (no SSH connection)
Run only in a dedicated Bash subshell with existing OpenSSH tools. No real account keys.
```bash
(
  keydir=$(mktemp -d) || exit 1
  ssh-keygen -t ed25519 -f "$keydir/training" || exit 1
  eval "$(ssh-agent -s)" || exit 1
  trap 'ssh-agent -k >/dev/null' EXIT
  ssh-add -t 3600 "$keydir/training"
  ssh-add -l
  ssh-add -d "$keydir/training"
  ssh-add -l
  printf 'Review disposable files in %s\n' "$keydir"
)
```

Enter a unique passphrase interactively. -s emits Bourne-shell environment assignments; eval executes trusted local agent output; subshell confines environment changes; trap stops this newly created agent at exit; -t sets max identity lifetime in seconds; -l lists fingerprints; -d removes specified identity. Last list should show no identities, which may return nonzero. No remote login or real keys modified. Scratch files remain for review; securely handle/remove only these exact disposable files, never existing ~/.ssh. If an existing agent is used for normal work, do not kill it or run ssh-add -D indiscriminately.

## Optional lab C — inspect isolated alias without connecting
Create a dedicated scratch config (not ~/.ssh/config):
```sshconfig
Host TrainingVPS
    HostName training.example.invalid
    IdentityFile ~/.ssh/training-placeholder
    Port 4444
    User trainingadmin
    IdentitiesOnly yes
    ForwardAgent no
```

Save to a new local file named training.conf in a scratch directory; chmod 600 training.conf. Run ssh -G -F training.conf TrainingVPS and inspect hostname, user, port, identityfile, identitiesonly, forwardagent. -G prints evaluated config; -F selects alternate config file. No network login or real key needed. Host is reserved invalid example; do not run ssh TrainingVPS against it. Real client config uses ~/.ssh/config (owner-only write), server authorized_keys holds public key. Host verification stays enabled.

## Troubleshooting
No agent socket: check SSH_AUTH_SOCK, use existing approved agent or start one in current shell. Agent has no identities: check intended agent, add exact approved key. Too many authentication failures: inspect configured identities and IdentitiesOnly. Permission denied: verify account, key, server policy and file owner/mode through approved console. Timeout: verify legitimate firewall and port. Host key changed: stop and independently verify. No live testing performed.
## References — reviewed December 13, 2026
- [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)
- [OpenSSH server options](https://manpages.ubuntu.com/manpages/noble/man5/sshd_config.5.html), [client options](https://manpages.ubuntu.com/manpages/noble/man5/ssh_config.5.html), [agent](https://man.openbsd.org/ssh-agent.1), [ssh-add](https://man.openbsd.org/man1/ssh-add.1)
- [Teleport access](https://goteleport.com/docs/get-started/access/), [server enrollment](https://goteleport.com/docs/get-started/connect/), [Ansible integration](https://goteleport.com/docs/connect-your-client/third-party/ansible/)
- [Ansible connection details](https://docs.ansible.com/projects/ansible/latest/inventory_guide/connection_details.html), [local inventory](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/host_list_inventory.html)
- [Passbolt encryption](https://www.passbolt.com/docs/user/introduction/how-passbolt-secures-your-data/), [Psono security](https://psono.com/security), [OpenBao secrets engines](https://openbao.org/docs/secrets/)
- [Proton Pass security](https://proton.me/pass/security), [Bitwarden security](https://bitwarden.com/help/bitwarden-security-white-paper/), [Passky](https://passky.org/)
- [Git documentation](https://git-scm.com/docs), [GitHub deployment](https://docs.github.com/en/actions/get-started/continuous-deployment), [GitLab](https://docs.gitlab.com/), [Bitbucket](https://www.atlassian.com/software/bitbucket/guides/getting-started/overview), [Gitea](https://docs.gitea.com/installation/comparison/), [OneDev](https://onedev.io/)

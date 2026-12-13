# Section 9 — Server management command reference

[Lesson](../09-Server-Management.md)

| Command or directive | Meaning and caveat |
|---|---|
| /etc/ssh/sshd_config | Server daemon configuration; includes and Match affect policy |
| ~/.ssh/config | Client configuration, not agent configuration |
| sudoedit /etc/ssh/sshd_config | Authorized admin edit; do not run on current host for lesson |
| PermitRootLogin no | Deny direct root SSH login |
| PubkeyAuthentication yes | Enable public key method |
| PasswordAuthentication no | Disable SSH password method only |
| KbdInteractiveAuthentication no | Disable keyboard-interactive method; review MFA dependencies |
| AuthenticationMethods publickey | Require public key authentication |
| X11Forwarding no | Disable X11 forwarding |
| Port 4444 | Illustrative listener port; check socket unit/firewall |
| AllowUsers trainingadmin | Restrict allowed SSH users; check recovery |
| sudo sshd -t | Validate server syntax and key sanity |
| sudo sshd -T | Print effective server config; -C evaluates connection context |
| sudo service ssh restart | Restart server service; source example not executed |
| systemctl status ssh.service ssh.socket | Inspect applicable service and socket units |
| ss -lnt | Local listening TCP sockets |
| ssh-keygen -t ed25519 -f PATH | Generate key pair at unique path |
| chmod 600 ~/.ssh/authorized_keys | Owner read/write only; check owner and directory |
| eval "$(ssh-agent -s)" | Start agent and set shell environment using local trusted output |
| SSH_AUTH_SOCK | Agent socket path |
| ssh-add -t 3600 KEY | Load identity with maximum one-hour lifetime |
| ssh-add -l | List fingerprints of loaded identities |
| ssh-add -d KEY | Remove specified identity |
| ssh-agent -k | Stop selected agent; only disposable agent in exercise |
| Host / HostName | Client alias / destination |
| IdentityFile | Configured local key path |
| User / Port | Remote account / connection port |
| IdentitiesOnly yes | Limit offered identities to configured identities |
| ForwardAgent no | Do not expose local agent through remote session |
| ssh -G -F training.conf TrainingVPS | Print resolved alternate client config, no connection |
| ssh MyVPS | Connect to configured authorized endpoint; verify server identity |
| ansible --version | Local installed version |
| ansible-inventory -i 'localhost,' --list | Show inline local inventory |
| ansible -c local -m ansible.builtin.debug | Run local debug module with explicit inventory/target |
| ansible-playbook --syntax-check | Validate playbook syntax |
| git switch -c NAME | Create/switch branch |
| git merge --no-ff NAME | Merge branch, explicitly creating merge commit where possible |
| git log --oneline --graph --all | View abbreviated history graph |
| git status --short | Concise working tree/index status |

No command executed on learner systems. Source agent ordering corrected: start/reuse agent on client, then load local private key. Keep host-key checks, recovery access and existing security protections. See [OpenSSH agent](https://man.openbsd.org/ssh-agent.1), [server options](https://man.openbsd.org/sshd_config), [client options](https://man.openbsd.org/ssh_config), [Ansible docs](https://docs.ansible.com/), [Git docs](https://git-scm.com/docs).

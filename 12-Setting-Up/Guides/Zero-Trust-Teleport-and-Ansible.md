# Zero Trust, Teleport and Ansible

[Lesson](../09-Server-Management.md)

## Zero Trust architecture
NIST treats identity, resource, device and context as inputs to explicit authorization, without assuming trust from network location. Policy engine makes decisions, enforcement point allows/denies access, telemetry supports reevaluation. Least privilege, short-lived access and auditability reduce exposure but do not eliminate risk.

## Teleport — centralized access
Teleport can enroll infrastructure into a cluster and issue short-lived SSH certificates signed by its CA. Auth service manages identity/roles and certificates, proxy mediates access, enrolled agent exposes resource according to policy. RBAC means role-based access control; certificate TTL limits lifetime, audit logs support accountability. MFA and access requests depend on configured policy/edition. Install only via supported official deployment guide in approved lab; inspect edition/license and prerequisites (DNS, TLS, cluster access and resource enrollment). No cluster required here. On an already configured approved client, tsh version checks tool version; tsh status reports current profile, not proof of access to every resource. Do not enroll or authenticate for conceptual exercise. For production plan CA/key protection, availability, recovery, retention and admin separation.

## Ansible — configuration automation
Control node runs modules/tasks against an inventory. Managed nodes typically use SSH on Linux; Windows commonly uses WinRM/PSRP. Playbooks describe desired tasks in YAML. Idempotence means repeating an operation converges without unnecessary changes where supported; not all modules or commands are idempotent. Check mode predicts some changes, not an absolute dry-run guarantee. Review inventory, credentials, privileges, changes and rollout batches.
Conditional installation for a compatible Debian-family control node: inspect apt-cache policy ansible-core; preview apt-get -s install ansible-core; sudo apt install ansible-core only if needed and approved; ansible --version verifies actual build. Use official docs for other distributions or isolated Python environment. No installation executed.

## Optional lab D — local-only Ansible practice
If ansible-core already available, run:
```bash
ansible --version
ansible-inventory -i 'localhost,' --list
ansible -i 'localhost,' localhost -c local -m ansible.builtin.debug -a 'msg=Training ready'
```

-i sets inventory; trailing comma means inline host list; -c local avoids SSH; -m selects module; -a supplies arguments. Debug outputs fixed text, no system configuration changes. Expected SUCCESS and message. If not installed, study the syntax without running. No remote machines or credentials.
Example playbook for a new scratch file:
```yaml
---
- name: Local learning only
  hosts: localhost
  connection: local
  gather_facts: false
  tasks:
    - name: Print a fixed message
      ansible.builtin.debug:
        msg: "Training ready"
```

ansible-playbook -i 'localhost,' --syntax-check training.yml validates syntax; --check can preview compatible tasks, and debug task has no state change. No remote inventory, become or secrets.

## Optional lab E — fleet design
Fictional 200 servers: categorize by environment/owner, grant named roles only for required resources, issue expiring credentials, preserve audit and emergency recovery. Teleport can supply short-lived access for Ansible via supported integration; Ansible applies reviewed configurations using staged rollout, first a canary, then small batches. Monitor failed changes and halt on unexpected results. No real infrastructure or account involved. Both products require operational maintenance. For a single learner server, ordinary SSH and versioned documentation may suffice.
## References — reviewed December 13, 2026
- [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)
- [OpenSSH server options](https://manpages.ubuntu.com/manpages/noble/man5/sshd_config.5.html), [client options](https://manpages.ubuntu.com/manpages/noble/man5/ssh_config.5.html), [agent](https://man.openbsd.org/ssh-agent.1), [ssh-add](https://man.openbsd.org/man1/ssh-add.1)
- [Teleport access](https://goteleport.com/docs/get-started/access/), [server enrollment](https://goteleport.com/docs/get-started/connect/), [Ansible integration](https://goteleport.com/docs/connect-your-client/third-party/ansible/)
- [Ansible connection details](https://docs.ansible.com/projects/ansible/latest/inventory_guide/connection_details.html), [local inventory](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/host_list_inventory.html)
- [Passbolt encryption](https://www.passbolt.com/docs/user/introduction/how-passbolt-secures-your-data/), [Psono security](https://psono.com/security), [OpenBao secrets engines](https://openbao.org/docs/secrets/)
- [Proton Pass security](https://proton.me/pass/security), [Bitwarden security](https://bitwarden.com/help/bitwarden-security-white-paper/), [Passky](https://passky.org/)
- [Git documentation](https://git-scm.com/docs), [GitHub deployment](https://docs.github.com/en/actions/get-started/continuous-deployment), [GitLab](https://docs.gitlab.com/), [Bitbucket](https://www.atlassian.com/software/bitbucket/guides/getting-started/overview), [Gitea](https://docs.gitea.com/installation/comparison/), [OneDev](https://onedev.io/)

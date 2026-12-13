# Password vaults, infrastructure secrets and encryption boundaries

[Lesson](../09-Server-Management.md)

## Definitions
Password manager generates/stores human credentials; secrets manager controls programmatic access to API tokens, database credentials, certificates and other machine secrets. E2EE protects content from intermediaries when endpoints hold decryption keys; client-side encryption describes where encryption occurs and can implement E2EE. At-rest encryption alone may allow server-side decryption. TLS protects transport. OpenPGP commonly encrypts content with a symmetric key and encrypts that key for authorized recipients; signatures authenticate data. Endpoint compromise, recovery mechanisms, metadata, sharing and configuration change threat models.

## Seven source-listed products individually
| Product | Purpose and design | Setup/first practice |
|---|---|---|
| [Proton Pass](https://proton.me/pass/security) | Personal/team vault; vendor documents E2EE for vault fields | Official app/extension, review publisher; fictional item and recovery plan |
| [Bitwarden](https://bitwarden.com/help/bitwarden-security-white-paper/) | Human credential vault with E2EE and hosted/self-hosted options | Official client; check current free limits and self-host requirements |
| [1Password](https://1password.com/) | Commercial human/team vault with account password and Secret Key in standard account model | Official supported client; no trial/purchase required for study; recovery policy varies |
| [Passbolt](https://www.passbolt.com/docs/user/introduction/how-passbolt-secures-your-data/) | Collaborative credential manager using OpenPGP and E2EE for secrets | Review official community/hosted setup; recovery and metadata configuration matter |
| [Psono](https://psono.com/security) | Client-side vault encryption plus transport and storage layers | Review official client/self-host docs; test fictional sharing plan |
| [Passky](https://passky.org/) | Password manager; vendor describes password encryption and hashing | Verify maintained client/release and recovery model before adoption |
| [OpenBao](https://openbao.org/docs/) | Infrastructure secret API, policy enforcement, static and dynamic secrets | Official deployment guide; inspect engines and lease lifecycle conceptually, not personal vault signup |

The source excludes Passbolt and Psono from E2EE; official Passbolt explicitly describes E2EE, and Psono documents client-side encryption. Do not present a blanket taxonomy or claim every field is protected equally. OpenBao server mediates secret access and may return decrypted material to authorized clients; it is not the same model as a human vault. Individual products' release versions, pricing, audits and installation compatibility not fully independently audited.

## Optional lab F — synthetic vault workflow
No real vault or account needed. Design three fictional entries: training website login, synthetic recovery code, dummy API token. Record owner, intended consumer, unique generated password requirement, MFA/recovery, sharing role and rotation policy; use obviously non-secret placeholder values, not real credentials. If an existing trusted vault is used privately, create an obviously synthetic entry, inspect generator/settings, delete only that entry after review. Do not paste actual secrets in chat/Git. Prefer strong unique master passphrase, MFA, independent recovery, authorized sharing, review sessions and exports. Encrypted backup must be tested; plaintext export is sensitive.

## Optional lab G — infrastructure secret lifecycle
Fictional OpenBao policy: application A may request its own short-lived database credential, application B cannot read it, operator revokes access when service retired. Dynamic lease expires according to configured engine; not every secret is dynamic. Store no literal credential in sample config; inject at runtime through approved secret store. Avoid logging values and broad wildcard permissions. Self-hosting requires TLS, authentication, encryption/recovery, patching, monitoring and backup. Marketplace image availability and security configuration are not verified here. No product installed or account connected.
## References — reviewed December 13, 2026
- [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)
- [OpenSSH server options](https://manpages.ubuntu.com/manpages/noble/man5/sshd_config.5.html), [client options](https://manpages.ubuntu.com/manpages/noble/man5/ssh_config.5.html), [agent](https://man.openbsd.org/ssh-agent.1), [ssh-add](https://man.openbsd.org/man1/ssh-add.1)
- [Teleport access](https://goteleport.com/docs/get-started/access/), [server enrollment](https://goteleport.com/docs/get-started/connect/), [Ansible integration](https://goteleport.com/docs/connect-your-client/third-party/ansible/)
- [Ansible connection details](https://docs.ansible.com/projects/ansible/latest/inventory_guide/connection_details.html), [local inventory](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/host_list_inventory.html)
- [Passbolt encryption](https://www.passbolt.com/docs/user/introduction/how-passbolt-secures-your-data/), [Psono security](https://psono.com/security), [OpenBao secrets engines](https://openbao.org/docs/secrets/)
- [Proton Pass security](https://proton.me/pass/security), [Bitwarden security](https://bitwarden.com/help/bitwarden-security-white-paper/), [Passky](https://passky.org/)
- [Git documentation](https://git-scm.com/docs), [GitHub deployment](https://docs.github.com/en/actions/get-started/continuous-deployment), [GitLab](https://docs.gitlab.com/), [Bitbucket](https://www.atlassian.com/software/bitbucket/guides/getting-started/overview), [Gitea](https://docs.gitea.com/installation/comparison/), [OneDev](https://onedev.io/)

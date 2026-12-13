# VPS setup — command reference

[Lesson](../08-VPS-Setup.md)

| Command / option | Meaning |
|---|---|
| ssh-keygen -t ed25519 -f vps-ssh | Generate Ed25519 key pair at chosen unused path; prompts for passphrase |
| -t | Key algorithm |
| -f | Filename/path |
| ssh-keygen -lf FILE.pub | Show public key fingerprint |
| ls -l vps* | Long listing of filenames matching shell glob |
| cat vps-ssh.pub | Display public key only |
| ssh root@SERVER_ADDRESS | Connect to owned server as root if allowed; verify host identity |
| adduser trainingadmin | Create named account on Debian/Ubuntu |
| usermod -aG sudo trainingadmin | Append supplementary sudo group; authorization depends on policy |
| su - trainingadmin | Start target login shell |
| whoami / id / sudo -l | Inspect effective user, groups, allowed sudo commands |
| mkdir -p ~/.ssh | Create missing SSH directory |
| chmod 700 ~/.ssh | Owner read/write/traverse; no group/other access |
| chmod 600 ~/.ssh/authorized_keys | Owner read/write only |
| touch ~/.ssh/authorized_keys | Create missing file or update timestamp, preserve contents |
| > | Redirect and truncate destination; dangerous for existing key list |
| >> | Append output; verify key and avoid duplicates |
| ssh -i /path/to/key USER@SERVER_ADDRESS | Select private key and account |
| ssh -p PORT USER@SERVER_ADDRESS | Select approved nondefault port |
| free -h / lscpu / df -h . | Local resource inventory |

Private keys never belong in Git or provider public-key fields. Source shows RSA output despite Ed25519 argument; actual algorithm comes from command and generated key. No commands run on learner's system. No real VPS, SSH endpoint, key, password or account created.

[OpenSSH manual](https://man.openbsd.org/ssh) · [ssh-keygen](https://man.openbsd.org/ssh-keygen.1) · [Akamai secure a Linode](https://techdocs.akamai.com/cloud-computing/docs/set-up-and-secure-a-compute-instance)

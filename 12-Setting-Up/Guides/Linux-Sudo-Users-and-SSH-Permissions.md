# Linux users, sudo and SSH file permissions

[Lesson](../08-VPS-Setup.md)

## Identity and privilege
root UID 0 is privileged. A normal account has UID, primary group, supplementary groups, home and shell. sudo checks policy before executing an authorized command as another user (typically root). Membership of sudo group on standard Debian/Ubuntu often grants admin rights but configuration can differ. Services should use distinct least-privileged identities. su - switches to a login shell, unlike sudo executing one command.

## Conditional administration on an owned disposable server only
The source demonstrates root login then adduser, usermod and su. Before changes verify account name unused (getent passwd trainingadmin should return no record), console recovery and existing access. Commands below require root or appropriate sudo authorization:
```bash
adduser trainingadmin
usermod -aG sudo trainingadmin
su - trainingadmin
whoami
id
sudo -l
```

adduser creates account; -a appends, -G selects supplementary groups; su - loads target login environment; whoami shows effective identity; id lists UID/GID/groups; sudo -l shows allowed commands, may prompt. Expected trainingadmin and sudo membership if configured. Do not run on daily-use WSL merely to practice. Verify actual sudoers policy, keep original working session.

## Key authorization without truncation
Run as the intended account, not root. Confirm the correct home and public key. In a new disposable account, create restrictive directory and file without replacing existing content:
```bash
mkdir -p "$HOME/.ssh"
chmod 700 "$HOME/.ssh"
touch "$HOME/.ssh/authorized_keys"
chmod 600 "$HOME/.ssh/authorized_keys"
ls -ld "$HOME/.ssh"
ls -l "$HOME/.ssh/authorized_keys"
```

mkdir -p creates directory if absent; chmod sets mode; touch creates missing file or updates timestamp, not content; ls -ld shows directory itself. Confirm owner matches intended user. Append only a verified public-key line if not already authorized using trusted provider/administration workflow; never overwrite an existing list with > as source example does. Use one line per key. StrictModes can reject unsafe permissions or ownership; home must not be writable by untrusted users.

## Optional lab E — permission model in scratch directory
```bash
root=$(mktemp -d) || exit 1
mkdir "$root/ssh-demo"
printf "%s\n" "Synthetic non-key text" > "$root/ssh-demo/example.txt"
chmod 700 "$root/ssh-demo"
chmod 600 "$root/ssh-demo/example.txt"
ls -ld "$root/ssh-demo"
ls -l "$root/ssh-demo/example.txt"
```

Expected drwx------ and -rw-------; 7=4 read+2 write+1 execute, 6=4+2; directory execute means traversal. Synthetic file is not authorized_keys and contains no credential. No user created or SSH daemon modified. Remove only known scratch file and empty directories if desired.

## Validation and recovery
Use a separate terminal to test new account's key login, then whoami, id and permitted sudo check. Preserve root session and provider console until confirmed. No automatic SSH policy changes; any later hardening requires configuration validation, tested alternative access and rollback. Do not disable root/password access prematurely. Never publish actual addresses, keys or account secrets.
## References — checked December 13, 2026
- [Akamai Create a Linode](https://techdocs.akamai.com/cloud-computing/docs/create-a-compute-instance)
- [Shared CPU](https://techdocs.akamai.com/cloud-computing/docs/shared-cpu-compute-instances)
- [Images](https://techdocs.akamai.com/cloud-computing/docs/images)
- [SSH keys](https://techdocs.akamai.com/cloud-computing/docs/manage-ssh-keys)
- [Secure a Linode](https://techdocs.akamai.com/cloud-computing/docs/set-up-and-secure-a-compute-instance)
- [OpenSSH ssh](https://man.openbsd.org/ssh), [ssh-keygen](https://man.openbsd.org/ssh-keygen.1), [sshd](https://man.openbsd.org/sshd.8), [sshd_config](https://man.openbsd.org/sshd_config)

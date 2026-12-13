# SSH keys and server identity

[Lesson](../08-VPS-Setup.md)

## Architecture
SSH client negotiates secure transport with server, verifies server host key, then authenticates user. User private key signs; public key verifies. Host key identifies server, not user. Known_hosts records trusted server identities; authorized_keys lists permitted user public keys. A key fingerprint is a digest representing public key data, not the key itself. Ed25519 is a signature algorithm, not the session encryption algorithm. SSH uses negotiated encryption for traffic. Passphrase protects stored private key; password is a separate account credential.

## Optional lab C — isolated key generation, no connection
Use owned Linux/WSL filesystem (not a Windows-mounted path for this permissions example):
```bash
keydir=$(mktemp -d) || exit 1
ssh-keygen -t ed25519 -f "$keydir/vps-training"
ls -l "$keydir"
ssh-keygen -lf "$keydir/vps-training.pub"
cat "$keydir/vps-training.pub"
```

mktemp creates unique directory; -t chooses algorithm; -f specifies file; enter strong passphrase interactively, never in command/history. ls lists files and modes; -l -f prints fingerprint of selected public key. cat displays public key only. Expected two files, private typically 600, public typically 644; public line starts ssh-ed25519. Actual fingerprint and sizes differ. No network or cloud provisioning. Store disposable key securely or remove exact files after confirming never authorized anywhere; never delete existing ~/.ssh keys.

## Optional lab D — connection plan, no live endpoint
For an existing owned authorized server, obtain exact server address, username, trusted host fingerprint from independent console, and matching private key. Verify fingerprint before accepting first connection. Example syntax (placeholders):
```bash
ssh -i /path/to/private-key trainingadmin@SERVER_ADDRESS
```

-i selects identity; user@host selects account and endpoint; default port 22 unless configured otherwise. -p PORT selects an approved nondefault port. If server identity changes, stop and verify legitimate change independently; do not blindly remove known_hosts or disable checking. Public key must be authorized for that exact account. Private key is never uploaded. Password authentication may be disabled; provider console recovery may be needed.

## Troubleshooting
Permission denied (publickey): confirm username, matching authorized public key, ownership/modes and server policy via approved console. Timeout: check provider status, route and permitted firewall path. Connection refused: service may not listen on expected endpoint. Unprotected private key warning: inspect exact file ownership/mode, do not weaken SSH checks. Lost key: use established recovery path and revoke old public key. No real credentials in documentation.
## References — checked December 13, 2026
- [Akamai Create a Linode](https://techdocs.akamai.com/cloud-computing/docs/create-a-compute-instance)
- [Shared CPU](https://techdocs.akamai.com/cloud-computing/docs/shared-cpu-compute-instances)
- [Images](https://techdocs.akamai.com/cloud-computing/docs/images)
- [SSH keys](https://techdocs.akamai.com/cloud-computing/docs/manage-ssh-keys)
- [Secure a Linode](https://techdocs.akamai.com/cloud-computing/docs/set-up-and-secure-a-compute-instance)
- [OpenSSH ssh](https://man.openbsd.org/ssh), [ssh-keygen](https://man.openbsd.org/ssh-keygen.1), [sshd](https://man.openbsd.org/sshd.8), [sshd_config](https://man.openbsd.org/sshd_config)

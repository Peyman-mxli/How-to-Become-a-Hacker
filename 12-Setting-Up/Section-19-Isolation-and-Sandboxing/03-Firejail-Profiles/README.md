# Firejail profiles and verification

Profiles declare restrictions and include reusable rules. System profiles are commonly in /etc/firejail; user profiles can be separate. Review actual profile and includes; package upgrades may alter defaults. Profile syntax is not shell syntax.

## Inspection
```bash
ls /etc/firejail/*.profile
firejail --help
man firejail-profile
```
Glob matches profiles; help reports installed flags; man documents syntax. Do not edit global profiles for learning. Example directives in a scratch profile: private, net none, caps.drop all, seccomp. Each means temporary home, restricted network, dropped capabilities and syscall filtering respectively. Compatibility depends on program/version.

## Synthetic validation
Create a unique temporary directory containing only a dummy text file in your own home, not personal data. Run firejail --private --net=none bash; compare visibility of dummy path, inspect /proc/self/status and ip link if available. Expected private home hides original home path in normal configuration; loopback may still exist. Exit and confirm host dummy file remains. Remove only known dummy file/directory. No live test executed. Do not treat a single successful access-denial check as proof that every path is protected.

## Limitations
Profiles may allow unexpected paths, GUI sockets or IPC; kernel/runtime bugs can bypass controls. Seccomp filtering is not a malware signature system. Avoid privileged apps or unknown code on sensitive host. Use a disposable VM for higher-risk analysis, with network policy and no sensitive shared folders. Review official security advisories.
Reference: https://manpages.ubuntu.com/manpages/noble/man5/firejail-profile.5.html

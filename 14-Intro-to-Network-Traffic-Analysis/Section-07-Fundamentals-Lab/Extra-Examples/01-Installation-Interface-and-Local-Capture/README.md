# Worked example — First bounded capture on an owned Linux instance

[Classroom](../../README.md)

Original optional practice: fictional, documentation-only addresses and authorized local data. Expected outcomes are not learner observations.

## Scope and prerequisites
Use approved WSL Ubuntu or a personal isolated lab, never another user's LAN. Local loopback validates capture mechanics, not physical LAN visibility. Tcpdump, GNU timeout and ping must be installed; no paid resource.

## Step-by-step
1. Run `command -v tcpdump` to verify executable lookup. Use `tcpdump --version` for the actual build.
2. Run `sudo tcpdump -D` to list available capture devices. Confirm lo available. Interface enumeration is not proof that all devices are authorized.
3. In terminal A run `sudo timeout -s INT 20 tcpdump -i lo -nn -c 4 'icmp and host 127.0.0.1'`. timeout bounds collection, -s INT sends interrupt, -i selects loopback, -nn numeric output, -c four matches, BPF constrains own local echo traffic.
4. Once listening, terminal B runs `ping -c 2 127.0.0.1`. Expected two echo requests and replies; timing and platform can change actual count. If timeout status 124 occurs inspect captured records independently. Interrupt if needed.

## Validate
Read source/destination, ICMP type and timestamps. Do not infer TCP sequences from ICMP. Record observed counts and limitations rather than claiming expected results. If no sudo access use the [offline fixture](../../README.md).

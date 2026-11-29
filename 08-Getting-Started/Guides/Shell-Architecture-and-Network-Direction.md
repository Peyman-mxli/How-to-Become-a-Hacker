# Shell architecture and network direction

A terminal, shell and TCP socket solve different problems. A shell interprets commands; a terminal provides display and input; TCP supplies an ordered byte stream, not authentication or terminal semantics. Reverse means the remote process initiates a connection; bind means a client connects to a remote listener; web means HTTP requests reach a server-side script. All three can indicate unauthorized execution when found outside expected administrative activity.

Netcat flags in the course: -l listening, -v verbosity, -n numeric addressing, -p local port (variant dependent). Bash redirection connects file descriptors; FIFOs carry data between processes; Python sockets and PowerShell TCP streams provide network I/O. These are conceptual components rather than a remote execution recipe.

Local commands: `ip a` for interface addresses, `ip route` for routes, `ss -ltn` for TCP listeners and `ss -tn` for TCP connections. Use `ss -ltnp` to inspect visible process associations (permissions may limit results). 0.0.0.0 is a wildcard IPv4 bind address; 127.0.0.1 is loopback. An illustrative VPN tun0 address is reachable only where routing and policy allow. SSH and WinRM provide authenticated remote administration. Monitor unexpected egress and ingress, process parentage and service privileges. A disconnected or stopped process may terminate a session; listeners may or may not accept multiple clients.

References: https://nmap.org/ncat/guide/ ; https://man7.org/linux/man-pages/man8/ss.8.html ; https://www.gnu.org/software/bash/manual/

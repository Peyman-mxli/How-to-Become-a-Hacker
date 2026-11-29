# Isolated cybersecurity practice

Purposefully vulnerable applications and VMs are designed to teach security concepts, not to serve real users. Juice Shop uses Node.js/Express/Angular; DVWA uses PHP/MySQL; Metasploitable provides intentionally vulnerable machine environments. Choose a lab only when it reinforces the current topic.

Use a disposable local VM or container network with only intended access, loopback for single-host demos, no public port forwarding, no real student records, private keys or production credentials. Separate vulnerable workloads from work and university networks, take snapshots where supported, record versions and reset or stop after practice. NAT alone is not a guarantee of isolation; inspect network and port-publishing settings. Obtain explicit authorization before any external testing.

The source names HTB Starting Point, Tracks, individual challenges/machines, Endgames, Fortresses and enterprise Pro Labs. Availability and pricing may change. No purchases or lab deployments required in Section 13. References: https://owasp.org/www-project-juice-shop/ ; https://github.com/digininja/DVWA ; https://github.com/rapid7/metasploitable3 ; https://app.hackthebox.com/starting-point

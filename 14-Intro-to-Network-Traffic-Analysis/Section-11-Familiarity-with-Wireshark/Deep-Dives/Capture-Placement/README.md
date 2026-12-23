# Capture placement and address families

[Deep dives](../README.md)

A Windows browser ordinarily sends traffic through the adapter chosen by Windows routing. WSL2 NAT has a guest virtual adapter and different addresses; mirrored mode changes the topology but still requires verifying which interface exposes packets. A VPN can show encrypted outer tunnel traffic on a physical adapter and inner packets on a tunnel interface. Do not change VPN, firewall or WSL configuration for a capture exercise. Select only the authorized observation point. IPv4 and IPv6 may coexist and temporary IPv6 addresses can rotate; a single IPv4 host filter will not capture IPv6. DNS may go through the configured resolver, browser DoH or VPN. All packets for a host address are not necessarily from the browser; confirm context and timestamps. Capture on the correct interface with bounded scope, record the actual filter and visibility limitations. Only publish anonymized evidence.

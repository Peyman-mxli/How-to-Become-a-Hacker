# Wireless networks: authentication, encryption and isolation

[Classroom](README.md)

WLANs use radio signals between clients and access points. Coverage, authentication, link protection and network access rules are distinct layers. Radio visibility does not imply permission to capture communications. An access point seen by a monitoring system may be an approved neighbor, a misconfigured owned device or a genuine rogue device; validate ownership before classifying it.

| Area | What to establish |
|---|---|
| Inventory | Approved APs, clients, owner, site scope |
| Authentication | Authorized users/devices and appropriate mode |
| Link protection | Appropriate encryption/protocol setting for environment |
| Coverage | Authorized survey and documented area; no neighboring traffic |
| Segmentation | Guest vs corporate vs wired boundaries; permitted flows |
| Monitoring | Alert process and authorized follow-up |

WPA2 and WPA3 are wireless security families with different modes and configuration details; support, migration and device compatibility vary. A guest's successful wireless authentication may be legitimate while access to an internal grade database remains disallowed. Evaluate both boundaries, not only radio signal strength. Capturing unauthorized traffic and intentionally interfering with networks is outside this lesson.

Use a fictional inventory/allowed-flow worksheet. Example: guest -> Internet via expected gateway allowed; guest -> corporate administration denied; corporate device -> approved intranet allowed by defined identity; corporate device -> administration remains role-controlled. Unmeasured flow must remain pending. [NIST 800-153](https://csrc.nist.gov/pubs/sp/800/153/final) is a historical lifecycle/configuration reference, not a complete current WPA3 configuration manual.

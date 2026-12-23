# Trust boundaries and lateral movement defenses

[Classroom](../README.md)

Lateral movement concerns crossing between systems or accounts; privilege escalation concerns increasing effective privileges. They can interact but neither entails the other. Distinguish network reachability from successful authentication and authorization to a resource. A diagram or open port is never proof of access.
 
Credential harvesting and pass-the-hash are threat concepts; use them to motivate unique credentials, protected authentication material, least privilege, network segmentation, monitoring and appropriate identity controls. Do not acquire or reuse credentials or interact with additional systems here. A synthetic flow matrix can represent expected reachability and owner-supplied observations while distinguishing blocked, permitted, untested and out-of-scope paths. [MITRE ATT&CK Lateral Movement](https://attack.mitre.org/tactics/TA0008/).

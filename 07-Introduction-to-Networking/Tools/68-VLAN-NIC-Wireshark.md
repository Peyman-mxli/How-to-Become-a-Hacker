# VLAN interfaces and offline packet analysis

## IEEE 802.1Q tagging and ISL
ISL (Inter-Switch Link) is obsolete Cisco proprietary encapsulation adding a 26-byte header and 4-byte trailer around original Ethernet frame; 802.1Q is interoperable modern tagging. Ordinary untagged Ethernet frame: destination MAC 6B, source MAC 6B, EtherType/length 2B, payload, FCS 4B. IEEE 802.1Q inserts 4 bytes after source MAC, before original EtherType/length; FCS recomputed. TPID 16 bits commonly 0x8100 for C-tag; other tag types e.g. 0x88a8 service tag. TCI 16 bits: PCP (priority code point) 3 bits, DEI (drop eligible indicator, formerly CFI) 1 bit, VID 12 bits. PCP 0–7 QoS marking, not guaranteed priority; DEI marks potential discard eligibility, not automatic drop. One tag identifies one VID; 4094 possible ordinary IDs, not 4094 VLANs in one frame. 802.1ad provider bridging (Q-in-Q, stacked tags) is legitimate service/customer separation, not synonymous with an attack.
```text
Untagged: [Dst MAC][Src MAC][Type/Length][Payload][FCS]
Tagged:   [Dst MAC][Src MAC][TPID][TCI][Type/Length][Payload][FCS]
TCI:      [PCP 3 bits][DEI 1 bit][VID 12 bits]
```
Original offline worked example PCP=5, DEI=0, VID=20: (5 << 13) | (0 << 12) | 20 = 40980 = 0xA014. TPID + TCI in network byte order: 81 00 A0 14. Decode VID=TCI & 0xFFF; PCP=(TCI>>13)&7; DEI=(TCI>>12)&1. Standard 1500-byte payload Ethernet frame 1518 bytes including FCS, 1522 with one tag, excluding preamble/IFG; captures often omit FCS and NIC offload may remove tag before capture. Stacked tags add more overhead; MTU/support must be checked. Tag insertion and removal happen at configured interfaces, not unconditional behavior on all ports.
## VLAN-capable NICs: Linux and Windows
Linux 802.1Q module can be built-in or loadable. Source uses sudo modprobe 8021q, lsmod | grep 8021, ip a, deprecated sudo vconfig add eth0 20, modern ip link. lsmod only shows loaded modules, not built-ins. Linux parent interface may be eth0 or enp...; VLAN subinterface eth0.20@eth0 indicates link parent. The source assigns 192.168.1.1/24 to VLAN 20, inconsistent with XQ subnet plan (VLAN 20=192.168.2.0/24); independent examples possible, but keep consistent here. Use an unused illustrative host 192.168.2.10/24, not gateway. On owned isolated lab with compatible trunk and authorized change, not ordinary home/work network or HTB unassigned targets:
```bash
sudo modprobe 8021q
lsmod | grep 8021
ip -br address
sudo ip link add link eth0 name eth0.20 type vlan id 20
sudo ip addr add 192.168.2.10/24 dev eth0.20
sudo ip link set dev eth0.20 up
ip -d link show eth0.20
ip -br address show eth0.20
# Cleanup only the lab interface created above:
sudo ip link delete eth0.20
```
ip link add creates virtual device; link selects parent; name labels subinterface; type vlan id sets tag; addr add configures IP; set up enables; -d detailed link metadata; delete removes subinterface. Expected illustrative eth0.20@eth0 UP, vlan protocol 802.1Q id 20, 192.168.2.10/24. Runtime config not necessarily persistent. nmcli (NetworkManager) can manage persistent profiles, vconfig deprecated. WSL2 usually virtual Ethernet, not direct physical trunk; do not run changes blindly, use isolated compatible VM or owned lab.
Windows Device Manager: Network adapters > approved physical Ethernet adapter > Properties > Advanced > VLAN ID (if supported) > value > OK. Driver labels vary; some omit this option; changes can disrupt connectivity. PowerShell inspection:
```powershell
Get-NetAdapter | Format-Table -AutoSize
Get-NetAdapterAdvancedProperty -Name "Ethernet 2" -DisplayName "VLAN ID"
```
Example only, authorized lab adapter with vendor support:
```powershell
Set-NetAdapter -Name "Ethernet 2" -VlanID 10
```
Administrator permission may be required. Record original configuration and restore it using supported method after lab. DisplayName localized/vendor-specific; Name placeholder. Example expected DisplayValue 10, RegistryKeyword may differ. No commands executed or driver compatibility tested.
### Wireshark and TShark
Offline filters vlan, vlan.id == 10, vlan.priority, vlan.dei (field names consult Wireshark reference), cdp, stp, vxlan. Existing authorized capture only:
```bash
tshark -r "example.pcapng" -Y vlan -T fields -e vlan.id | sort -n -u
```
-r reads capture; -Y display filter; -T fields output selected fields; -e vlan.id select VID; sort -n numeric, -u unique. Multiple tags may produce multiple values per row; use -E occurrence=a and split comma-separated values if needed, then sort. Source example IDs 1,2,3,7,10,20,30,40,50,60,70,80,90,121,125,224 are supplied example output, not our result; no capture supplied. Do not infer all network VLANs from capture visibility. Wireshark packet detail expands 802.1Q header to show PCP/DEI/VID. Original mock visual frames replace external screenshots, not actual capture screenshots.

## Official references
- [Cisco IOS](https://www.cisco.com/c/en/us/products/ios-nx-os-software/ios-technologies/index.html)
- [Cisco VLAN trunk configuration](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan-trunks.html)
- [Cisco enable secret command](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/security/d1/sec-d1-cr-book/sec-cr-e1.html)
- [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1Q/10323/)
- [Linux ip-link](https://man7.org/linux/man-pages/man8/ip-link.8.html)
- [Microsoft Set-NetAdapter](https://learn.microsoft.com/en-us/powershell/module/netadapter/set-netadapter)
- [Microsoft Get-NetAdapterAdvancedProperty](https://learn.microsoft.com/en-us/powershell/module/netadapter/get-netadapteradvancedproperty)
- [Wireshark VLAN fields](https://www.wireshark.org/docs/dfref/v/vlan.html)
- [TShark](https://www.wireshark.org/docs/man-pages/tshark.html)
- [RFC 7348 VXLAN](https://www.rfc-editor.org/rfc/rfc7348)
- [RFC 8365 EVPN overlays](https://www.rfc-editor.org/rfc/rfc8365)
- [Scapy documentation](https://scapy.readthedocs.io/en/latest/)
- [Yersinia manual](https://linux.die.net/man/8/yersinia)

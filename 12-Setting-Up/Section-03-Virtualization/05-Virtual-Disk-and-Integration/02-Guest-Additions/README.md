# VirtualBox Guest Additions — guest drivers and integration

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## What they do
Guest Additions install inside supported guest OSes. They improve display resizing, input integration, performance and optional features such as shared folders, clipboard and drag/drop. They differ from host Extension Pack. They are drivers and services, so version and kernel compatibility matter. Host integration reduces isolation and is not needed in every guest.

## Installation steps
In a trusted guest, first snapshot if appropriate and check official guest/version instructions. From running VirtualBox VM menu choose Devices → Insert Guest Additions CD Image. In Windows guest, open virtual CD and run matching official installer, review driver/publisher prompts and reboot. In supported Linux guest, consult Oracle's distro-specific prerequisite instructions; kernel headers/build tools may be needed. Some distro packages or prebuilt Kali images already supply guest integration; inspect before adding duplicate components. Do not execute unknown scripts as root. Use matching trusted host-provided ISO or approved distro packages.

## Verify with read-only commands
Linux guest:
```bash
command -v VBoxControl
lsmod | grep -E '^vbox'
```

First checks command availability; second filters loaded module names. Output varies by guest driver/kernel support; absence is not definitive failure. Windows guest may use Device Manager and installed applications to inspect drivers. Resize the trusted guest window and observe display behavior if supported.

## Integration examples and security
Shared folder exposes a host path; use dedicated nonsecret folder, read-only if sufficient, never entire host drive. Clipboard/drag-drop move data across isolation; keep disabled unless necessary. USB passthrough may remove device from host and expose it to guest. For this section no integration need is assumed.

## Troubleshooting
Display not resizing: check guest tools version, graphics settings, reboot status. Linux build errors: check matching headers and supported kernel; do not disable security verification. Prebuilt Kali may already have guest tools. Uninstall via documented guest method if required.

## References
- [Oracle Guest Additions](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/guestadditions.html)
- [Kali pre-made VM](https://www.kali.org/docs/virtualization/import-premade-virtualbox/)

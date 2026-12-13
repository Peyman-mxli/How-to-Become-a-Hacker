# Kasm registry, Brave and Parrot OS

A workspace definition references a container image or other supported resource, with CPU/RAM limits, access policy and session configuration. Installing a workspace definition/image differs from installing an application on the local host.

## Brave browser workflow
In authorized Kasm admin console open Workspaces > Registry (labels vary by release). Search Brave, inspect publisher, version/tag, architecture, resource requirements and policy. Install trusted compatible entry if available; wait until image ready. Switch to user Workspaces, select Brave and launch. Expected new remote session; navigate to a harmless training page, not a suspicious link. Verify clipboard and download restrictions using synthetic text. Delete test session and confirm its state; check persistence settings before claiming data removal. Do not sign into personal accounts.

Brave is a Chromium-based browser with privacy features, not a guarantee of anonymity. Local native install is unnecessary for Kasm workspace; for standalone use consult https://brave.com/download/ and verify publisher. Kasm image may have different update lifecycle.

## Parrot OS workflow
Parrot is a Debian-family security-oriented Linux distribution. Search official trusted registry for compatible Parrot workspace if offered, review image architecture and policy, launch and inspect cat /etc/os-release as normal user. No live target testing. The image is a container userspace, not a full separate guest kernel. If absent, do not download an untrusted imitation; use official Parrot resources and supported Kasm images. No new package or VM required.
References: https://docs.kasm.com/ ; https://parrotsec.org/ ; https://brave.com/

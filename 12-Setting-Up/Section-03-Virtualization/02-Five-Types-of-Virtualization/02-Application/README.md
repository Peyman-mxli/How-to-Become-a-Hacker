# Type 2 of 5 — Application virtualization

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## Definition and distinctions
Application virtualization decouples an application from a conventional installation on the user's OS. It may package dependencies into an isolated runtime, stream or remotely present an app, or use an application-specific virtual execution environment. This is a broad category, not a synonym for containers. A remote app runs elsewhere and sends display/input; a container usually executes processes locally or on a remote container host with a shared kernel. A VM virtualizes an entire computer.

## How it works
User/application interface → runtime or delivery layer → isolated dependencies or remote server → OS resources. The runtime resolves library versions, permissions and filesystem visibility. A container image provides layered filesystem/configuration; a running container adds runtime state. A container does not automatically provide VM-equivalent security. Docker is a useful illustrative packaging technology, not the only implementation.

## Installation/setup
Use existing Docker Desktop if installed and its licensing fits the use; follow official Windows setup for a new install only if needed. Verify Docker engine context, no need to install a second daemon inside WSL. Do not mount sensitive host folders, use privileged flags or expose ports unnecessarily.

## Practical example
```bash
docker version
docker context show
docker run --rm hello-world
```

docker version shows client and server if engine reachable; context show identifies selected engine; run creates and starts a container from image, downloading if absent; --rm removes the stopped container, not the image. hello-world is a benign official test image. Requires approved internet if not cached. Expected Hello from Docker message; no listening port or host mounts. If daemon unavailable, open existing Docker Desktop or consult its settings rather than reinstalling. Review image provenance before pulling.

Optional offline analogy: Python virtual environment isolates dependency installation paths, not kernel or process security. It demonstrates dependency separation but is not a security sandbox. In an owned new folder, python -m venv .venv creates a local environment; .venv's interpreter can be used without globally changing dependencies. Remove only that dedicated folder when no longer needed.

## Use cases and limits
Consistent app runtime, Dev/Test parity, centralized delivery, legacy app compatibility where supported. Benefits do not imply every app runs everywhere; kernel/architecture, licensing, hardware and network dependencies still matter. Never run unknown images as privileged.

## Review
Image vs container? Template vs running/stopped instance. Container vs VM? Shared kernel versus guest OS kernel. Is venv a hypervisor? No.

## Official references
- [IBM application virtualization](https://www.ibm.com/think/topics/application-virtualization)
- [Docker containers](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
- [Docker Windows installation](https://docs.docker.com/desktop/setup/install/windows-install/)

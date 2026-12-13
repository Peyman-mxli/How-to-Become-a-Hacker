# Images, layers and Dockerfiles

An image contains immutable filesystem layers plus metadata. Tags are mutable labels; digests identify content. A container adds writable state. Registry stores image manifests and layers; pull downloads, push uploads. Never push secrets or private data.

## Minimal original example
Create a new scratch folder with hello.py containing print("HTB container training") and Dockerfile:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY hello.py .
USER 65534:65534
CMD ["python", "hello.py"]
```
FROM selects base image, WORKDIR sets directory, COPY adds a specific file, USER sets numeric non-root identity, CMD default exec-form process. No dependency download needed; production pin digest and update intentionally.
```bash
docker build -t htb18-python:demo .
docker run --rm --read-only --network none htb18-python:demo
docker image inspect htb18-python:demo
```
build creates image from current context; -t names tag; . context. run --read-only prevents root filesystem writes; --network none disables ordinary network access; --rm removes container. Expected output HTB container training. inspect returns metadata JSON; do not publish private image environment. Cleanup docker image rm htb18-python:demo only if no longer needed. Never remove shared base images indiscriminately.

## Reproducibility
Use lockfiles, .dockerignore, small build contexts, multi-stage builds when useful, CI tests and image scanning. Build secrets should use supported secret mounts, not ARG/ENV or copied .env. Deleting a secret in later layer does not remove it from earlier layers.
Reference: https://docs.docker.com/build/concepts/dockerfile/

# Deployment and troubleshooting
[Docker Desktop](../Section-18-Containers/05-Docker-Desktop-WSL2/README.md) · [Dockerfiles](../Section-18-Containers/06-Docker-Images-and-Dockerfiles/README.md) · [Flask lab](../Section-18-Containers/10-Container-Security-and-Flask-Lab/README.md)

| Symptom | Check | Response |
|---|---|---|
| Missing CLI | command -v docker / Get-Command docker | Verify existing install |
| Daemon unavailable | docker version, context ls | Start correct engine, check integration |
| Port occupied | Host listeners, docker ps | Choose unused loopback port |
| Container exits | docker ps -a, docker logs NAME | Review process error |
| Build fails | Dockerfile step and logs | Fix reproducibly, redact secrets |
| Data missing | Volume mapping | Restore approved backup, avoid prune |
| Permission denied | Ownership, user, mount mode | Least privilege, not chmod 777 |
| Wrong architecture | Manifest and host | Choose compatible image |

Build/test/promote same verified digest; externalize runtime configuration. No actual execution.

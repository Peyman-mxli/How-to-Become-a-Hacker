# Compose, networking and persistent storage

Compose defines related services in YAML and manages them on a Docker host. A bridge network enables service communication; published ports expose selected services on host. A volume is engine-managed persistence, bind mount maps a host path. Neither replaces backup.

## Original local lab
Create compose.yaml in new scratch directory:
```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "127.0.0.1:8089:80"
    mem_limit: 128m
```
services defines workloads; image identifies artifact; ports binds loopback only; mem_limit constrains memory. Tag is educational, not immutable production pin.
```bash
docker compose -p htb18demo config
docker compose -p htb18demo up -d
docker compose -p htb18demo ps
docker compose -p htb18demo logs web
docker compose -p htb18demo down
```
-p project name scopes resources; config validates/resolves YAML (may show secrets); up starts; -d detached; ps status; logs output; down removes project containers/network. Check port/name before use. Visit http://127.0.0.1:8089; expected default nginx page. Do not use down -v on important data.

## Persistence exercise
```bash
docker volume create htb18-data
docker run --rm -v htb18-data:/data alpine sh -c 'echo training > /data/demo.txt'
docker run --rm -v htb18-data:/data:ro alpine cat /data/demo.txt
docker volume rm htb18-data
```
Use unique disposable volume. -v maps named volume; :ro read-only; sh -c executes supplied harmless command; cat reads persisted text. Expected training after first container is removed. Final rm destroys data; verify volume belongs to lab.
References: https://docs.docker.com/compose/ and https://docs.docker.com/engine/storage/volumes/

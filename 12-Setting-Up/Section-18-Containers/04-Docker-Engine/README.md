# Docker Engine — native Linux

The docker CLI sends API requests to dockerd; containerd manages lifecycle and an OCI runtime such as runc creates isolated processes. Registry stores images; local engine stores layers, containers, networks and volumes.

## Installation options
For a dedicated Ubuntu host only:
```bash
cat /etc/os-release
command -v docker
apt-cache policy docker.io
apt-get -s install docker.io
sudo apt update
sudo apt install docker.io
sudo systemctl status docker --no-pager
sudo docker version
```
Distribution package path is simple; upstream Docker CE has separate repository setup and packages docker-ce, docker-ce-cli, containerd.io, docker-buildx-plugin and docker-compose-plugin. Follow official signed repository instructions; do not mix conflicting packages. systemctl queries daemon status on systemd hosts. sudo docker version checks both CLI and daemon. Docker group/socket access is effectively highly privileged. Do not grant casually. Do not install this inside WSL alongside working Desktop.

## Lifecycle
```bash
docker pull hello-world
docker image ls
docker run --rm hello-world
docker ps -a
```
pull fetches image; image ls lists local images; run creates/starts a container; --rm removes its stopped container; ps -a lists all containers, including stopped. Expected hello message then exit. Pull requires network and registry access. Use sudo only on authorized native engine where necessary; Desktop generally uses normal CLI. Image remains after --rm.
```bash
docker run -d --name htb18-web -p 127.0.0.1:8088:80 nginx:alpine
docker logs htb18-web
docker stop htb18-web
docker rm htb18-web
```
-d detached; --name assigns unique name; -p binds host loopback 8088 to container 80. Check name and port unused, use trusted image, browse localhost:8088. logs reads stdout/stderr; stop requests graceful exit; rm deletes stopped container. Avoid global prune. Tag mutable; production pin a verified digest. Older engines may have localhost publication caveats; keep engine patched.
References: https://docs.docker.com/engine/install/ubuntu/ and https://docs.docker.com/reference/cli/docker/

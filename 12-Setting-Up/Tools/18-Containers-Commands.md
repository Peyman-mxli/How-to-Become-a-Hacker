# Container command reference
| Command | Meaning |
|---|---|
| sudo apt update | Refresh package indexes |
| sudo apt install docker.io | Install native distro engine, if appropriate |
| docker version | Client/server versions |
| docker context ls | Engine endpoints |
| docker run --rm hello-world | Disposable test |
| docker ps -a | All container states |
| docker image ls | Local images |
| docker logs NAME | Read logs |
| docker stop NAME | Stop instance |
| docker rm NAME | Delete stopped instance |
| docker build -t TAG . | Build from context |
| docker compose config | Resolve configuration |
| docker compose up -d | Start detached |
| docker compose down | Remove project containers/network |
| lxc-checkconfig | Check standalone LXC kernel support |
| lxc launch IMAGE NAME | Create/start LXD instance |
| lxc exec NAME -- COMMAND | Run inside LXD |
| vagrant validate | Validate Vagrantfile |
| vagrant up --provider=virtualbox | Start VM |
| vagrant ssh | Connect |
| vagrant halt | Stop |
| vagrant destroy | Delete VM, destructive |

See expanded chapters for arguments and examples. Use unique disposable names, never global pruning.

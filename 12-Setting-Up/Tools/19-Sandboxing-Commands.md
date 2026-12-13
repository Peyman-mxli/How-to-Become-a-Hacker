# Sandboxing command reference

| Command | Meaning |
|---|---|
| apt-cache policy firejail firejail-profiles firetools | Inspect package candidates |
| sudo add-apt-repository ppa:deki/firejail | Historical source PPA; modifies APT trust |
| sudo apt-get update | Refresh package indexes |
| sudo apt-get install firejail firejail-profiles | Install engine and profiles if appropriate |
| firejail | Start sandboxed shell |
| firejail --private --net=none bash | Temporary home and restricted network shell |
| firejail --list | List active sandboxes |
| firejail --tree | Display process hierarchy |
| sudo apt install firetools -y | Install GUI; -y auto-confirms |
| firetools | Start GUI as normal user |
| curl -O URL | Download using remote filename |
| tar -tf ARCHIVE | List archive contents |
| tar -xf ARCHIVE | Extract archive |
| sudo bash kasm_release/install.sh | Run reviewed installer on dedicated supported host |

Use actual verified package/release names. Never run the historical installer blindly. No commands executed.
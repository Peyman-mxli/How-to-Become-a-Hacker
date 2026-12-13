# Vagrant — reproducible environments

Vagrant consumes a Ruby Vagrantfile and delegates creation to provider. It is not a hypervisor. Boxes are base VM artifacts; provisioning runs setup scripts. Bundled VirtualBox, Hyper-V and Docker providers differ; VMware needs provider plugin and utility. Vagrant distribution/licensing and box terms can differ; review official releases.

## Installation
On Windows use official Vagrant installer and a compatible already-approved provider. If Chocolatey already present, choco install vagrant is an alternative; install virtualbox only if needed. Historical cinst means choco install, cyg-get is not required. Do not use remote IEX bootstrap. On full Ubuntu native host, inspect apt-cache policy vagrant virtualbox virtualbox-dkms and simulate installation before installing. DKMS compiles modules for host kernel; do not do this in WSL. Use official HashiCorp package instructions for supported release. Check vagrant --version and vagrant plugin list. Do not disable Hyper-V, WSL2 or security to accommodate VirtualBox.

## VM example (conditional)
In new scratch folder, create Vagrantfile:
```ruby
Vagrant.configure("2") do |config|
  config.vm.box = "bento/ubuntu-24.04"
  config.vm.synced_folder ".", "/vagrant", disabled: true
  config.vm.provider "virtualbox" do |vb|
    vb.memory = 1024
    vb.cpus = 1
  end
end
```
Check box exists for host architecture/provider and trust publisher before download; example name not independently verified. configure selects config schema; box selects artifact; synced_folder disables default sharing; provider sets resources. No public network or forwarded ports declared.
```bash
vagrant validate
vagrant up --provider=virtualbox
vagrant status
vagrant ssh
vagrant halt
vagrant destroy
```
validate syntax; up downloads/provisions and boots; status state; ssh enters VM (exit returns); halt stops; destroy permanently removes this project's VM after prompt. Check correct directory and unused environment. Box cache persists. If provider unsupported, do not run up.

## Docker provider alternative
In a separate scratch directory use:
```ruby
Vagrant.configure("2") do |config|
  config.vm.provider "docker" do |d|
    d.image = "nginx:alpine"
    d.has_ssh = false
  end
end
```
vagrant validate; vagrant up --provider=docker; vagrant status; vagrant destroy. Existing compatible Docker engine required; no SSH expected, no port publication. Provider behavior varies. Prefer direct Docker CLI for this course unless Vagrant specifically needed.
References: https://developer.hashicorp.com/vagrant/docs/installation and https://developer.hashicorp.com/vagrant/docs/providers and https://developer.hashicorp.com/vagrant/docs/providers/docker

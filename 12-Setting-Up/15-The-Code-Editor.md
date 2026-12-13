# 15 — The Code Editor

Module 12 | Section 15/22 | December 13, 2026

[Module index](README.md) · [VS Code setup](Guides/VS-Code-Setup-and-Development.md) · [Extension catalog](Guides/VS-Code-Extensions-Catalog.md) · [Neovim](Guides/Neovim-Installation-and-Modal-Editing.md) · [NvChad](Guides/NvChad-Isolated-Configuration.md) · [Commands](Tools/15-Code-Editor-Commands.md) · [Visual atlas](Assets/15-The-Code-Editor.svg) · [Offline learning](Assets/15-The-Code-Editor-Interactive.html)

## Objectives
Compare graphical and terminal editors, install supported builds, understand all sixteen source-listed extensions plus the HTB theme, select Python environments, learn Neovim modal editing and configure NvChad without destroying existing settings.

## Source overview
The lesson discusses writing, testing and debugging, VS Code with integrated terminal, Git, language support and extensions, then Neovim and NvChad. Source asserts Neovim is faster and GUI editors can pressure 16 GB RAM; actual memory and latency depend on plugins, language servers, project size and active processes. VS Code is a code editor that can provide IDE-like features; Neovim is a modal editor that can also have GUI front ends. Neither benchmarked here.

## VS Code
The source installs a historical Ubuntu AMD64 DEB (1.99.3) using sudo apt install ./FILE.deb, then code. Use supported current official build, correct architecture and actual filename. Existing Windows VS Code and WSL integration suffice; no duplicate Linux GUI install. Source uses Ctrl+P then ext install silofy.hackthebox inside Quick Open, not shell; alternative CLI code --install-extension silofy.hackthebox. Choose color theme via Ctrl+K Ctrl+T. Review publisher and compatibility. The sixteen extensions cover general (7), Python (5), Docker (2), Git (1), AI (1); catalog explains each. Official Marketplace now states Container Tools replaces legacy Docker extension; use ms-azuretools.vscode-containers for new reviewed setup. Remote Containers now called Dev Containers (same extension ID). Python interpreter must match project environment. Extensions may execute code; inspect publishers, use Workspace Trust, separate temporary profile, avoid exposing secrets to remote tools or AI. Free editor does not imply every service/AI feature free.

## Neovim
Source uses curl -LO latest archive, sudo rm -rf /opt/nvim, sudo tar -C /opt -xzf archive, appending PATH in .zshrc. -L follows redirects, -O saves remote filename; latest is mutable. Deletion is destructive and path differs from extracted directory /opt/nvim-linux-x86_64. Prefer reviewed version/architecture, inspect archive, extract into new user-owned empty path; avoid deleting any current editor. PATH append may select earlier installed nvim; verify command -v nvim and nvim --version. .zshrc only affects interactive Zsh. Neovim uses Normal, Insert, Visual and Command-line modes. Source vimtutor may require Vim installed; Neovim provides :Tutor. DAP is Debug Adapter Protocol; plugin and language adapter configuration may be needed. LSP supplies language intelligence, not identical to DAP.

## NvChad
NvChad is curated Neovim configuration/starter, not a separate editor. Source clones starter into ~/.config/nvim, which assumes absent or empty destination; do not replace existing config. Current Neovim NVIM_APPNAME allows a separate named config/data/state/cache namespace (not a security sandbox). Review NvChad prerequisites, plugins and version; initial launch may download executable code and parsers. Source Space then t then h opens theme picker in its configuration; verify actual key mappings. Learn plain Neovim before installing a framework.

## Status
No mandatory question or graded practical in supplied source; XP not visible. No editor installed, extension added, plugin downloaded, source file edited or project configuration changed. Optional exercises documented only; no runtime benchmarks or tests. Section 11 question acceptance remains unverified. Next actual Section 16/22.
## Official references — reviewed December 13, 2026
- [VS Code CLI](https://code.visualstudio.com/docs/configure/command-line), [profiles](https://code.visualstudio.com/docs/configure/profiles), [Workspace Trust](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust), [extension security](https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security), [WSL](https://code.visualstudio.com/docs/remote/wsl)
- [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers), [legacy Docker](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker), [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
- [Neovim installation](https://neovim.io/doc/install/), [startup and NVIM_APPNAME](https://neovim.io/doc/user/starting.html), [interactive tutor](https://neovim.io/doc/user/pi_tutor/)
- [NvChad installation](https://nvchad.com/docs/quickstart/install/), [post-installation](https://nvchad.com/docs/quickstart/post-install/), [themes](https://nvchad.com/themes/)

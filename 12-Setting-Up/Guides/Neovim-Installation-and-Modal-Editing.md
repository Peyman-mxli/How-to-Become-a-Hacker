# Neovim — installation and modal editing

[Lesson](../15-The-Code-Editor.md)

## Installation and source commands
Source curl -LO downloads latest nvim-linux-x86_64.tar.gz (-L follows redirects, -O keeps remote filename); latest changes. Source sudo rm -rf /opt/nvim recursively and forcibly deletes that path; not necessary and may delete existing files. Source sudo tar -C /opt -xzf archive extracts gzip tar into /opt; -C changes target directory, -x extracts, -z gzip, -f archive filename. Actual archive directory differs from /opt/nvim. Source echo 'export PATH="$PATH:/opt/nvim-linux-x86_64/bin"' >> ~/.zshrc appends shell startup text; duplicate entries and earlier PATH binaries can cause confusion; only interactive Zsh reads it. Avoid all destructive changes.
On Debian/Ubuntu inspect command -v nvim, apt-cache policy neovim, apt-get -s install neovim. If current candidate meets needs and approved, sudo apt install neovim. For newer supported release consult official installation, choose matching uname -m and reviewed version, verify checksum/provenance and inspect tar -tzf ARCHIVE before extracting into a new user-owned directory. Run explicit binary path first; no global PATH changes necessary. Verify nvim --version. No install.

## Modes
Normal is navigation/edit commands; Insert types text; Visual selects; Command-line accepts Ex commands. Esc returns to Normal. :Tutor opens Neovim's interactive tutor; vimtutor is separate Vim utility and may not be present. :help opens docs.

## Optional lab D — scratch editing
```bash
root=$(mktemp -d) || exit 1
nvim --clean "$root/note.txt"
```

--clean skips normal user config and plugins, not a security sandbox. Press i, type Training note, Esc, :w then Enter, :q then Enter. Reopen and verify. :wq saves and quits, :q! discards unsaved changes, :qa quits all windows subject to unsaved buffers. Never use forced quit when unsaved work matters. Expected note exists; no actual run.
| Normal command | Function |
|---|---|
| h/j/k/l | Move left/down/up/right |
| w/b | Next/previous word |
| 0/$ | Line start/end |
| gg/G | First/last line |
| i/a | Insert before/after cursor |
| v | Visual character selection |
| yy/p | Yank line / put |
| dd | Delete line into register |
| u/Ctrl+r | Undo/redo |
| /text then n | Search / next match |
| :w, :q, :wq | Save, quit, save and quit |

## Optional lab E — language tooling
LSP provides language-server completion, navigation and diagnostics; Tree-sitter parses syntax; DAP connects debugger and language-specific adapter. None is equivalent to interpreter/runtime. Review plugin dependencies and actual version. Use plain Neovim to edit synthetic Python from VS Code guide, run separately with existing interpreter and inspect output. No plugin installed, no speed comparison performed.
## Official references — reviewed December 13, 2026
- [VS Code CLI](https://code.visualstudio.com/docs/configure/command-line), [profiles](https://code.visualstudio.com/docs/configure/profiles), [Workspace Trust](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust), [extension security](https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security), [WSL](https://code.visualstudio.com/docs/remote/wsl)
- [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers), [legacy Docker](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker), [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
- [Neovim installation](https://neovim.io/doc/install/), [startup and NVIM_APPNAME](https://neovim.io/doc/user/starting.html), [interactive tutor](https://neovim.io/doc/user/pi_tutor/)
- [NvChad installation](https://nvchad.com/docs/quickstart/install/), [post-installation](https://nvchad.com/docs/quickstart/post-install/), [themes](https://nvchad.com/themes/)

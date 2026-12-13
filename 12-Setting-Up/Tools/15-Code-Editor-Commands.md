# Section 15 — editor commands and shortcuts

[Lesson](../15-The-Code-Editor.md) · [17 extension entries](../Guides/VS-Code-Extensions-Catalog.md)

| Command | Explanation |
|---|---|
| sudo apt install ./FILE.deb | Install reviewed local Debian package and dependencies; actual filename required |
| code | Start VS Code |
| code . | Open current directory; WSL integration may install server components |
| code --version | Inspect version |
| code --list-extensions --show-versions | Inventory extensions |
| code --install-extension ID | Install/update exact reviewed Marketplace ID |
| code --uninstall-extension ID | Remove exact selected extension after review |
| code --profile NAME PATH | Open folder with selected named profile |
| Ctrl+P then ext install silofy.hackthebox | Source Quick Open extension command, not shell |
| Ctrl+Shift+X | Extensions view |
| Ctrl+Shift+P | Command Palette |
| Ctrl+K then Ctrl+T | Color theme picker |
| F5 | Start configured debugger; inspect launch configuration |
| curl -LO URL | Follow redirects and save using remote filename; review source |
| sudo rm -rf /opt/nvim | Source destructive removal, not recommended or executed |
| sudo tar -C /opt -xzf ARCHIVE | Extract gzip archive to /opt; inspect contents and prefer isolated user-owned directory |
| tar -tzf ARCHIVE | List gzip archive contents |
| echo 'export PATH=...' >> ~/.zshrc | Append shell startup text; avoid duplicate entries |
| command -v nvim | Resolve binary path |
| nvim --version | Check version |
| nvim --clean FILE | Start without normal user configuration; not sandbox |
| git clone URL PATH | Clone reviewed repo into unused destination |
| NVIM_APPNAME=NAME nvim | Use separate Neovim namespace; not sandbox |
| vimtutor | Vim tutorial utility if installed |
| :Tutor | Neovim interactive tutorial |
| :help | Built-in help |
| i / Esc | Enter Insert / return to Normal |
| v | Visual selection |
| h j k l | Navigate left, down, up, right |
| yy / p / dd | Yank line / put / delete line |
| u / Ctrl+r | Undo / redo |
| :w / :q / :wq | Save / quit / save and quit |
| :q! | Quit and discard unsaved changes |
| :checkhealth | Inspect Neovim configuration and dependency health |
| Space then t then h | Source NvChad theme picker; confirm actual mapping |

All commands explained for study only. No installed software, projects or settings changed. See [VS Code CLI](https://code.visualstudio.com/docs/configure/command-line) and [Neovim docs](https://neovim.io/doc/user/).

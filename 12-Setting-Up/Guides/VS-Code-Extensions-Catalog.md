# VS Code — all sixteen lesson extensions plus theme

[Lesson](../15-The-Code-Editor.md)

Seven general, five Python, two container, one Git and one AI extension are listed in the source table (16 total); the separately introduced theme is entry 17. Each entry gives its purpose, source ID, conditional installation command and small example. Inspect the linked Marketplace publisher, release, license, compatibility, dependencies and privacy before installation. Commands are optional and not executed. Except for Docker/Container Tools and Dev Containers, current availability and release status of every individual listing were not independently audited. Never install all automatically.

## 1. Better Comments
- Marketplace: https://marketplace.visualstudio.com/items?itemName=aaron-bond.better-comments
- Purpose: Color-code comment categories.
- Installation (after review): `code --install-extension aaron-bond.better-comments`.
- Example: Write synthetic TODO and question comments; compare highlighting. Does not enforce linting.

## 2. Material Icon Theme
- Marketplace: https://marketplace.visualstudio.com/items?itemName=PKief.material-icon-theme
- Purpose: File and folder icons.
- Installation (after review): `code --install-extension PKief.material-icon-theme`.
- Example: Choose File Icon Theme; view a scratch .py and .json file. Icons do not prove file type.

## 3. Postman for VS Code
- Marketplace: https://marketplace.visualstudio.com/items?itemName=Postman.postman-for-vscode
- Purpose: Compose and test HTTP requests.
- Installation (after review): `code --install-extension Postman.postman-for-vscode`.
- Example: Use an existing authorized local test endpoint or mock; inspect method/status; never send real tokens to external endpoints.

## 4. Remote SSH
- Marketplace: https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh
- Purpose: Edit files on authorized SSH host.
- Installation (after review): `code --install-extension ms-vscode-remote.remote-ssh`.
- Example: Review Remote-SSH: Connect to Host; verify host identity, user and server install prerequisites. No actual connection.

## 5. Quicktype
- Marketplace: https://marketplace.visualstudio.com/items?itemName=quicktype.quicktype
- Purpose: Generate types/models from structured data.
- Installation (after review): `code --install-extension quicktype.quicktype`.
- Example: Use fake JSON {"name":"Training","count":2}; review generated type before saving. No private schema sent.

## 6. Prettier
- Marketplace: https://marketplace.visualstudio.com/items?itemName=esbenp.prettier-vscode
- Purpose: Format supported code/data.
- Installation (after review): `code --install-extension esbenp.prettier-vscode`.
- Example: Format a scratch JSON file; review diff. Does not format Python by default; use appropriate language formatter.

## 7. Peacock
- Marketplace: https://marketplace.visualstudio.com/items?itemName=johnpapa.vscode-peacock
- Purpose: Distinguish workspaces with UI colors.
- Installation (after review): `code --install-extension johnpapa.vscode-peacock`.
- Example: Set a unique workspace color on a scratch folder; review .vscode changes.

## 8. Python
- Marketplace: https://marketplace.visualstudio.com/items?itemName=ms-python.python
- Purpose: Interpreter selection and Python tooling.
- Installation (after review): `code --install-extension ms-python.python`.
- Example: Select existing interpreter and run synthetic script; debugging/language features may use companion extensions.

## 9. Python Auto VENV
- Marketplace: https://marketplace.visualstudio.com/items?itemName=WolfiesHorizon.python-auto-venv
- Purpose: Virtual environment automation.
- Installation (after review): `code --install-extension WolfiesHorizon.python-auto-venv`.
- Example: Review settings and whether it creates/activates environments; only test scratch folder. Built-in Python environment features may overlap.

## 10. Python Indent
- Marketplace: https://marketplace.visualstudio.com/items?itemName=KevinRose.vsc-python-indent
- Purpose: Python indentation assistance.
- Installation (after review): `code --install-extension KevinRose.vsc-python-indent`.
- Example: Type a synthetic if block and press Enter; compare indentation; review conflicts.

## 11. Indent Rainbow
- Marketplace: https://marketplace.visualstudio.com/items?itemName=oderwat.indent-rainbow
- Purpose: Visualize indentation levels.
- Installation (after review): `code --install-extension oderwat.indent-rainbow`.
- Example: View nested synthetic Python/YAML; colors do not prove syntax correctness.

## 12. AREPL
- Marketplace: https://marketplace.visualstudio.com/items?itemName=almenon.arepl
- Purpose: Live Python evaluation.
- Installation (after review): `code --install-extension almenon.arepl`.
- Example: Review auto-evaluation behavior before use; only harmless arithmetic in disposable file, never untrusted code or secrets.

## 13. Docker (legacy)
- Marketplace: https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker
- Purpose: Container and image tooling.
- Installation (after review): Use current replacement: `code --install-extension ms-azuretools.vscode-containers`. Historical source ID retained above.
- Example: Source-listed ID; official Marketplace says replaced by Container Tools (ms-azuretools.vscode-containers). Inspect existing Docker state only; no build/pull/delete.

## 14. Dev Containers (Remote Containers)
- Marketplace: https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers
- Purpose: Develop inside container environment.
- Installation (after review): `code --install-extension ms-vscode-remote.remote-containers`.
- Example: Inspect trusted .devcontainer configuration; do not open unreviewed project or run build hooks. No new container.

## 15. GitLens
- Marketplace: https://marketplace.visualstudio.com/items?itemName=eamodio.gitlens
- Purpose: Git history, blame and repository insights.
- Installation (after review): `code --install-extension eamodio.gitlens`.
- Example: Inspect synthetic commit history and line provenance; some features may require paid plan/account.

## 16. Continue
- Marketplace: https://marketplace.visualstudio.com/items?itemName=Continue.continue
- Purpose: AI coding assistance.
- Installation (after review): `code --install-extension Continue.continue`.
- Example: Review provider and context transmission; ask about synthetic snippet only if already configured. Model access may cost money.

## 17. Hack The Box theme
- Marketplace: https://marketplace.visualstudio.com/items?itemName=silofy.hackthebox
- Purpose: Editor color theme.
- Installation (after review): `code --install-extension silofy.hackthebox`.
- Example: Select using Preferences: Color Theme; use temporary profile; no branding implies security.

## Management
Use a temporary profile, install one extension at a time, verify behavior and resource use. code --list-extensions --show-versions inventories installed extensions. code --uninstall-extension ID removes a selected extension; review before removing. Extensions view can disable per workspace. Do not disable Workspace Trust or bypass publisher warnings. Remote extension hosts and local extension hosts are different. AI and API clients can handle private data, require accounts or incur charges; no real credentials used. All examples unexecuted.
## Official references — reviewed December 13, 2026
- [VS Code CLI](https://code.visualstudio.com/docs/configure/command-line), [profiles](https://code.visualstudio.com/docs/configure/profiles), [Workspace Trust](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust), [extension security](https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security), [WSL](https://code.visualstudio.com/docs/remote/wsl)
- [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers), [legacy Docker](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker), [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
- [Neovim installation](https://neovim.io/doc/install/), [startup and NVIM_APPNAME](https://neovim.io/doc/user/starting.html), [interactive tutor](https://neovim.io/doc/user/pi_tutor/)
- [NvChad installation](https://nvchad.com/docs/quickstart/install/), [post-installation](https://nvchad.com/docs/quickstart/post-install/), [themes](https://nvchad.com/themes/)

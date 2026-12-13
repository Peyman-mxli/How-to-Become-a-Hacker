# VS Code — install, profiles and development workflow

[Lesson](../15-The-Code-Editor.md) · [Extension catalog](VS-Code-Extensions-Catalog.md)

## Installation and environment
Use official https://code.visualstudio.com/download and matching architecture. Source DEB filename is historical; sudo apt install ./ACTUAL_FILENAME.deb installs a local file using APT dependencies. ./ matters: relative local path rather than repository package name. Review source and dependency changes, do not run historical version unnecessarily. code launches editor when CLI installed. Windows installer and WSL extension allow editing Linux files with native Windows UI and remote extension host; no second graphical editor needed. In a trusted existing WSL project, code . opens current directory; first use may install server components. Do not execute for conceptual practice on production project.

## Optional lab A — inventory
```bash
code --version
code --list-extensions --show-versions
```

Outputs installed version and extension IDs, may expose environment details; keep private. No install. Ctrl+Shift+X opens Extensions; Ctrl+Shift+P Command Palette; Ctrl+P Quick Open; Ctrl+K Ctrl+T theme picker; Ctrl+backtick terminal; F5 starts configured debugging (review launch target). Keyboard shortcuts vary with OS and user mappings.

## Optional lab B — dedicated training profile
Create a temporary profile using Profiles UI; open new scratch folder. A profile groups settings, shortcuts and extensions, not a security sandbox. CLI code --profile "HTB Training" PATH opens named profile (may create it). Install reviewed theme using Quick Open ext install silofy.hackthebox or code --install-extension silofy.hackthebox --profile "HTB Training"; inspect publisher and current availability. Set via theme picker. Never bulk-install all listed extensions without reviewing purpose, permission and overlap. Workspace Trust restricts some actions in untrusted projects; it is not a full sandbox. Do not enable execution of downloaded tasks/config blindly.

## Optional lab C — Python workflow
Use scratch folder and already installed Python. Create note.py containing:
```python
def unique_values(records):
    return sorted(set(records.values()))

if __name__ == "__main__":
    result = unique_values({"alpha": 3, "beta": 1, "gamma": 3})
    print(result)
    assert result == [1, 3]
```
Original synthetic example inspired by source screenshot description, not transcription. Function extracts values, set removes duplicates, sorted orders numbers, assert checks expected result (not production validation). Select interpreter via Python: Select Interpreter; use actual existing Python environment and python note.py (or python3 on Linux); expected [1, 3]. Breakpoint on result assignment, F5 with reviewed Python debugger config, step over and inspect result. Debugger extension may be needed. Do not change UniTrack environment or dependencies. No execution claimed.

## Settings and trust
User/profile settings differ from .vscode/settings.json; tasks.json and launch.json can run commands; review before trust. Git view stages/reviews changes; do not publish .env, keys or tokens. Remote SSH uses authorized host and verified fingerprint; Dev Containers can execute build/post-create commands and mount files. AI may transmit code to service; review settings, model, charges and data policy. No actual remote connection or extension installation.
## Official references — reviewed December 13, 2026
- [VS Code CLI](https://code.visualstudio.com/docs/configure/command-line), [profiles](https://code.visualstudio.com/docs/configure/profiles), [Workspace Trust](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust), [extension security](https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security), [WSL](https://code.visualstudio.com/docs/remote/wsl)
- [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers), [legacy Docker](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker), [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
- [Neovim installation](https://neovim.io/doc/install/), [startup and NVIM_APPNAME](https://neovim.io/doc/user/starting.html), [interactive tutor](https://neovim.io/doc/user/pi_tutor/)
- [NvChad installation](https://nvchad.com/docs/quickstart/install/), [post-installation](https://nvchad.com/docs/quickstart/post-install/), [themes](https://nvchad.com/themes/)

# Cross-platform reproducible terminal setup
Use a version-controlled folder for templates, documentation and per-OS bootstrap scripts. Separate shared intent (editor, keybinding conventions, color scheme, model choice) from platform-specific paths and package managers. Windows uses PowerShell, Linux/macOS typically Bash or Zsh. Command names and modifier keys differ; map equivalent actions rather than forcing identical keys. Existing Windows Terminal, WSL, Docker and VS Code need not be replaced.

## Safe setup workflow
1. Inventory existing tools and versions; run supplied read-only scripts.
2. Back up relevant user settings privately, excluding tokens and logs from public repository.
3. Review official installation instructions for missing tools, install individually only when needed.
4. Merge version-appropriate configuration templates; never overwrite entire user config.
5. Validate JSON syntax, model ID and local endpoint; test benign prompt.
6. Document actual output, rollback path and platform differences.

PowerShell script uses Get-Command and Get-ChildItem conventions; shell script uses command -v and uname. Both are inventories, not installers. Run in fresh scratch workspace with appropriate shell and policy. Keep secrets in approved local store; do not commit .env, .venv, model weights, logs or private configs. No VPS or paid tooling required. Review changes with git diff before commit.

## Keyboard productivity
Use terminal focus, command history, completion, editor search and pane navigation. Prefer semantic actions such as search, split and switch rather than exact shortcuts that may conflict on macOS/Windows. Check installed Wave/Warp keybinding settings and preserve accessibility. A single screen and mouse-free operation are optional preferences, not measures of skill.

# Terminal AI command reference
| Command | Purpose |
|---|---|
| python3 -m venv .venv | Create dedicated environment |
| source .venv/bin/activate | Activate POSIX shell |
| .\.venv\Scripts\Activate.ps1 | Activate PowerShell when allowed |
| .\.venv\Scripts\python.exe -m pip install lmstudio | Install SDK using explicit interpreter |
| python -m pip show lmstudio | Inspect package metadata |
| python -m pip freeze | List environment packages |
| nvim mycode.py | Edit Python file |
| :wq | Save and quit Neovim |
| python mycode.py MODEL_ID | Run local SDK example |
| python structured_demo.py MODEL_ID | Generate and validate structured response |
| curl http://127.0.0.1:1234/v1/models | Discover local model identifiers |
| wsh editconfig waveai.json | Edit current Wave modes |
| python -m json.tool waveai.example.json | Validate JSON syntax |
| sudo apt install ./ACTUAL_FILENAME.deb | Install reviewed local Debian package |
| warp-terminal | Launch Warp when installed |
| deactivate | Leave activated venv |

Source venv dot means current directory; dedicated .venv preferred. -m runs module; source applies script to current shell; sudo elevates package installation only. Never weaken security policy or execute generated shell commands. All commands documented, not executed on learner host.

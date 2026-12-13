# Python virtual environments
A venv isolates installed Python packages and interpreter entrypoints, not files/network or malicious code. A project can have its own dependency versions. Source python3 -m venv . creates environment files in current directory; prefer .venv.

## Linux/macOS
```bash
mkdir terminal-ai-demo && cd terminal-ai-demo
python3 -m venv .venv
source .venv/bin/activate
python -m pip --version
python -m pip install lmstudio
python -m pip show lmstudio
deactivate
```
mkdir creates unique directory, && proceeds only on success, -m runs module, source applies PATH changes in current shell. pip --version shows actual path, show reports package metadata. On Ubuntu install python3-venv only if missing after checking candidate. Check SDK Python requirement before install. Do not use sudo pip.

## Windows PowerShell
```powershell
mkdir terminal-ai-demo
cd terminal-ai-demo
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install lmstudio
.\.venv\Scripts\python.exe -m pip show lmstudio
```
Direct interpreter avoids activation policy issues. Optional activation .\.venv\Scripts\Activate.ps1 if allowed; deactivate exits. CMD uses .venv\Scripts\activate.bat. VS Code select interpreter from .venv. Do not bypass organizational execution policy.

## Reproducibility
python -m pip freeze lists installed packages; review before saving requirements.txt; pin reviewed dependencies, recreate per OS rather than copying .venv. Ignore .venv/, __pycache__/, .env and private config. Remove only a confirmed disposable environment after stopping processes. Expected pip path includes .venv; not tested. Reference https://docs.python.org/3/library/venv.html

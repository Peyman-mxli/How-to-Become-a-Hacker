# pipx — isolated Python CLI installations
pipx creates separate virtual environments for CLI applications and exposes entrypoints on PATH. It is not pip for a project venv. On Ubuntu:
```bash
apt-cache policy pipx
sudo apt install pipx
pipx ensurepath
pipx --version
pipx list
```
ensurepath adjusts PATH setup; reopen shell if required. install app with pipx install NAME, inspect with pipx list, upgrade only intentionally with pipx upgrade NAME, remove with pipx uninstall NAME. Python version requirements vary: Posting 2 current package may require newer Python than 3.11; check metadata, do not replace system Python. Posting 3 no Python runtime required. PEP 668 protects distro Python; avoid --break-system-packages. Reference https://pipx.pypa.io/latest/how-to/install-pipx.html

# Curlie — cURL wrapper
Curlie delegates requests to curl and adds HTTPie-like syntax and output. Useful for interactive debugging; standard curl is preferable for predictable machine output. Check command -v curl, curl --version and command -v curlie. Choose official release matching architecture or, if Go already installed, go install github.com/rs/curlie@latest (pin reviewed version for reproducibility). Ensure Go binary directory on PATH; verify curlie --help. Source webinstall command downloads and executes a script; inspect first:
```bash
curl -fsSL https://webinstall.dev/curlie -o curlie-install.sh
less curlie-install.sh
```
-f fail on HTTP error, -s quiet, -S errors, -L follow redirects, -o output. Review script and secondary downloads before choosing to run bash curlie-install.sh. No installer executed.
```bash
curlie GET http://127.0.0.1:8766/health
curlie GET http://127.0.0.1:8766/health Accept:application/json
curlie POST http://127.0.0.1:8766/items title=demo
```
Compare with curl -i on same fixture. Inspect status, headers and JSON; display colors are not additional server evidence. Original cat API example retrieves image metadata including URL/dimensions; no live call needed. If curlie absent, check PATH/architecture; if curl missing install trusted package. Avoid copying auth headers. Uninstall using the selected install method only. References https://github.com/rs/curlie and https://webinstall.dev/curlie/

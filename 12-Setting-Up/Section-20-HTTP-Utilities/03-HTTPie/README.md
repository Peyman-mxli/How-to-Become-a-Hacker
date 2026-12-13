# HTTPie CLI
HTTPie is a standalone HTTP client with human-friendly syntax and JSON handling. It is an inspiration for Curlie, not its dependency. On Ubuntu inspect apt-cache policy httpie or use pipx install httpie if appropriate; do not install globally into externally managed Python. Verify http --version and http --help.
```bash
http GET http://127.0.0.1:8766/health Accept:application/json
http GET http://127.0.0.1:8766/search q=='training example'
http POST http://127.0.0.1:8766/items title=demo
http --headers GET http://127.0.0.1:8766/health
```
METHOD explicit, Header:Value header, == query parameter, = string JSON field, := typed JSON field, --headers output headers. Use chapter 09 fixture. Expected 200 health/search, 201 POST. --check-status helps scripts detect HTTP errors; check installed help. For cleanup pipx uninstall httpie only if installed for lab. Reference https://httpie.io/docs/cli

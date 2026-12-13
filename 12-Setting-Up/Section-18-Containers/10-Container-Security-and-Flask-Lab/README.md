# Container security and Flask lab

Threats: untrusted images, dependencies, excessive privileges, exposed daemon, secrets in layers, host mounts, public ports, shared kernel vulnerabilities. Use trusted registries, reviewed digests, non-root user, resource limits, scanning, patching, restricted ports, runtime secrets and backups. Avoid privileged mode and Docker socket mounts. Rootless mode has compatibility limits.

## Original local lab
Create new scratch directory, not UniTrack. app.py:
```python
from flask import Flask
app = Flask(__name__)
@app.get("/health")
def health():
    return {"status": "ok"}
```
requirements.txt: Flask and gunicorn on separate lines. Pin reviewed versions in production; versions not audited here. Dockerfile:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
USER 65534:65534
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--worker-tmp-dir", "/tmp", "app:app"]
```
FROM base image; WORKDIR directory; COPY selected files; RUN build-time dependency install; USER non-root; EXPOSE metadata; CMD exec-form WSGI process, app:app module/object. 0.0.0.0 inside container is needed for forwarded port; host binding remains loopback. .dockerignore: .env, .git, .venv, __pycache__, *.pem on separate lines.
```bash
docker build -t htb18-flask:demo .
docker run -d --name htb18-flask -p 127.0.0.1:8090:8000 --memory 256m --cpus 1 --cap-drop ALL --security-opt no-new-privileges htb18-flask:demo
curl http://127.0.0.1:8090/health
docker logs htb18-flask
docker stop htb18-flask
docker rm htb18-flask
```
Check unique name/unused port. --memory and --cpus constrain resources, --cap-drop ALL removes capabilities, no-new-privileges blocks new privilege gains. Expected JSON {"status":"ok"}. PowerShell use curl.exe or Invoke-RestMethod. Check logs and dependency installation if failure. Clean up only disposable image/container. No actual runtime test.

## UniTrack / ProTrack-MX
Design only: preserve database TLS validation, managed PostgreSQL, runtime deployment secrets, separate persistent photo storage and backups. Never bake credentials or private keys into layers. CI builds and tests image; promote same verified digest, validate health and migrations. No project changes.

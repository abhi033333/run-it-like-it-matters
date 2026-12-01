# Run It Like It Matters — on your laptop

A beginner-friendly FastAPI service packaged with Docker Compose. It has a health endpoint, an information endpoint, a Docker healthcheck, a configured restart policy, and pytest tests.

## What you need

- Windows 11
- Docker Desktop for Windows, using its Linux/WSL 2 engine
- Git, if you want to publish the project to GitHub

Python does not need to be installed separately to run the service or its
tests. Docker installs and runs the Python environment inside the container.

## Start the service

1. Open the project folder in File Explorer.
2. Click the address bar, type `powershell`, and press **Enter**. This opens
   PowerShell in the project folder.
3. Make sure Docker Desktop says it is running.
4. Type this command and press **Enter**:

   ```powershell
   docker compose up --build
   ```

This is the one-command start. The first run downloads the Python base image
and installs packages, so it can take a few minutes. Leave this PowerShell
window open while you use the service.

Open these addresses in a web browser:

- Health: <http://localhost:8000/health>
- Service information: <http://localhost:8000/info>
- Interactive API page: <http://localhost:8000/docs>

The health response should be `{"status":"ok"}`. The info response includes
the service name, version, and Python version in the container.

To stop the service, click the PowerShell window and press **Ctrl+C**. To
remove the stopped container, run:

```powershell
docker compose down
```

## Run the tests

Open a second PowerShell window in the project folder using the File Explorer
address bar steps above. Run:

```powershell
docker compose run --rm api python -m pytest -v -p no:cacheprovider
```

This uses the same Docker image as the service and automatically removes the
temporary test container when pytest finishes. Two tests check the health and
info endpoints.

## Reliability behavior

- Docker checks `/health` inside the container every 30 seconds. It waits up
  to 10 seconds at startup and marks the container unhealthy after three
  failed checks.
- restart: unless-stopped configures Docker to restart the service after an eligible container exit. Docker Desktop must remain running for restart recovery.
- The restart policy does not restart a container after you intentionally
  stop the Compose project with **Ctrl+C** or `docker compose down`.

## Troubleshooting

### `docker` is not recognized

Open Docker Desktop and wait until it says it is running. Close PowerShell,
open a new PowerShell window from the project folder, and try again. If it
still fails, restart Windows and check Docker Desktop is installed.

### Docker cannot connect to its engine

Open Docker Desktop and wait for the engine to finish starting. If Docker
Desktop shows an error, follow its prompt and restart Windows if requested.

### Port 8000 is already in use

Another application is using port 8000. Close that application, then run
`docker compose up --build` again.

### The browser cannot open the service

Keep the PowerShell window running. Wait for a message that Uvicorn is
running, then refresh <http://localhost:8000/health>. If there is an error
in PowerShell, copy it so it can be diagnosed.

### Check whether the container is healthy

In another PowerShell window, run:

```powershell
docker compose ps
```

The status should eventually include `healthy`. `starting` is normal during
the first few seconds.

## Project files

- `app/main.py` — the FastAPI service and its two endpoints
- `tests/test_main.py` — endpoint tests
- `Dockerfile` — instructions for building the service image
- `compose.yaml` — one-command startup, port mapping, healthcheck, and restart
- `requirements.txt` — Python packages installed in the image

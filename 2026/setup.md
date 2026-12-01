# Setup

## Dev Container

The whole Python environment lives in a Docker container, so nothing besides Docker itself has to be installed in WSL. The container only exists locally and is never published.

1. Make sure Docker is running (e.g. Docker Desktop on Windows with WSL integration).
2. In VS Code (connected to WSL), install the **Dev Containers** extension (`ms-vscode-remote.remote-containers`) once.
3. Open this folder in VS Code and run **Dev Containers: Reopen in Container** from the command palette.

The first open pulls the `python:3.12` base image and runs `pip install -r 2026/requirements.txt` inside the container. The integrated terminal then runs inside the container, which is the shell you use to work with Python:

``` bash
cd 2026
python solutions/day_01.py
```

### Installing packages

All packages have to be added to `2026/requirements.txt`. Then either run

``` bash
pip install -r 2026/requirements.txt
```

in the container terminal, or rebuild with **Dev Containers: Rebuild Container** so the change is baked into future containers as well.

### Shell without VS Code

``` bash
docker run -it --rm -v "$PWD":/work -w /work python:3.12 bash
```
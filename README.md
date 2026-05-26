# monitoring-server

## Badges

![Pipeline Status](https://devops.telecomste.fr/fise2-projet-devops/2026/group4/monitoring_server/badges/main/pipeline.svg)
![Coverage](https://devops.telecomste.fr/fise2-projet-devops/2026/group4/monitoring_server/badges/main/coverage.svg)
![Docker Image](https://img.shields.io/docker/v/parzyval54/monitoring_server/latest)

## Overview

`monitoring-server` is a lightweight system monitoring server built with **FastAPI**. It collects real-time metrics (CPU, RAM, disk, network) and exposes them through a REST API. It is designed to run as a standalone Docker container — no setup required beyond a single `docker run`.

---

## 🚀 Quick Start (Docker)

The recommended way to run the server is via the pre-built Docker image published on Docker Hub.

**1. Pull the image:**

```sh
docker pull parzyval54/monitoring_server:latest
```

**2. Run the container:**

```sh
docker run -p 8000:8000 parzyval54/monitoring_server:latest
```

The API is now available at **http://localhost:8000**.

> Optional environment variables can be passed with `-e`:
> ```sh
> docker run -p 8000:8000 \
>   -e AGENT_VERSION=2.0.0 \
>   -e AGENT_DESCRIPTION="My monitoring server" \
>   parzyval54/monitoring_server:latest
> ```

---

## 🛠️ Local Development Setup

Prerequisites: **Python 3.12+**, **git**

**1. Clone the repository:**

```sh
git clone https://devops.telecomste.fr/fise2-projet-devops/2026/group4/monitoring_server.git
cd monitoring_server
```

**2. Create and activate a virtual environment:**

```sh
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install dependencies:**

```sh
# Runtime only
pip install -r requirements.txt

# Development (tests, linting, coverage)
make environment
```

**4. Run the test suite:**

```sh
make test
```

**5. Launch the application:**

```sh
make run        # production mode
make debug      # development mode with hot-reload
```

> Run `make help` to list all available commands.

---

## ⚙️ Configuration

All configuration is done via environment variables:

| Variable | Values | Default | Description |
|----------|--------|---------|-------------|
| `AGENT_ENV` | `local` \| `production` | `production` | `local` enables hot-reload |
| `AGENT_VERSION` | any string | `1.0.0` | Version exposed at `/version` |
| `AGENT_DESCRIPTION` | any string | `api for python agent` | Description exposed at `/version` |
| `AGENT_DEBUG` | `true` \| `false` | `false` | Enable debug/verbose mode |
| `AGENT_NICKNAME` | any string | `""` | Custom nickname for the agent |

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `GET` | `/version` | Application version and description |
| `GET` | `/metrics/v1/cpu/usage` | CPU usage |
| `GET` | `/metrics/v1/ram/usage` | RAM usage |
| `GET` | `/metrics/v1/disk/usage` | Disk usage |
| `GET` | `/metrics/v1/network/usage` | Network usage |
| `POST` | `/logs/parse` | Parse Apache/Nginx log files |

Interactive API documentation is available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🔄 CI/CD

The GitLab CI pipeline runs automatically on every push and includes the following stages:

| Stage | Description |
|-------|-------------|
| `build-ci-image` | Builds the internal Python CI image |
| `lint` | Runs `ruff` linter |
| `test` | Runs the test suite |
| `coverage` | Generates coverage report |
| `build-app-image` | Builds and pushes the app image to Docker Hub *(main branch only)* |

The production image is automatically published to [`parzyval54/monitoring_server`](https://hub.docker.com/r/parzyval54/monitoring_server) on every merge to `main`.

# Agent-py

## Coverage  

![Coverage](https://devops.telecomste.fr/fise2-projet-devops/2026/group4/monitoring_server/badges/main/coverage.svg)
## Pipeline Status
![Pipeline Status](https://devops.telecomste.fr/fise2-projet-devops/2026/group4/monitoring_server/badges/main/pipeline.svg)

Agent-py is a lightweight monitoring server that collects system metrics such as CPU, RAM, disk, and network usage, and exposes them through a FastAPI-based API.

It is designed for users who want to monitor local servers in a simple and efficient way.

### Requirements

- Python > 3.12
- virtualenv [intall](https://virtualenv.pypa.io/en/latest/installation.html)

## Install project

Prerequisites: Python 3.12+ and git installed on your machine.

1. Clone the repository and move into it:

```sh
git clone https://devops.telecomste.fr/fise2-projet-devops/2026/group4/monitoring_server.git
cd monitoring_server
```

2. Create and activate a virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
```

3. Install runtime requirements (for production/runtime use):

```sh
pip install -r requirements.txt
```

4. (Optional) Install development requirements (for testing, linting, coverage):

```sh
pip install -r requirements.dev.txt
# or use the Makefile helper:
make environment
```

5. Run the test suite to verify the install:

```sh
make test
```

6. Launch the application:

```sh
# run in normal mode
make run

# run in debug mode (hot-reload, local env)
make debug
```

Notes:
- If you used `make environment`, the virtualenv is created at `.venv` and the dependencies from `requirements.dev.txt` are installed.
- To remove the virtual environment run `make clean`.

## Configuration

Environment variables to customize the application behavior:

| Variable | Values | Default | Description |
|----------|--------|---------|-------------|
| `AGENT_ENV` | `local` \| `production` | `local` | Execution mode: `local` enables hot-reload, `production` disables it |
| `AGENT_VERSION` | any string | `1.0.0` | Application version exposed at `/version` endpoint |
| `AGENT_DESCRIPTION` | any string | — | Application description exposed at `/version` endpoint |
| `AGENT_DEBUG` | `true` \| `false` | `false` | Enable verbose logging and debug mode |

**Example (production setup):**

```sh
export AGENT_ENV=production
export AGENT_VERSION=2.0.0
export AGENT_DESCRIPTION="Production Monitoring Server"
export AGENT_DEBUG=false
make run
```

## Usage

1. Start the application:

```sh
make run        # production mode
make debug      # development mode with hot-reload
```

2. Access the API documentation:
   - Interactive Swagger UI: http://localhost:8000/docs
   - ReDoc documentation: http://localhost:8000/redoc

3. The application runs 2 concurrent threads:
   - **API thread**: Exposes metrics endpoints (CPU, RAM, disk, network, logs)
   - **Monitor thread**: Collects and updates system metrics every few seconds

4. Available endpoints:
   - `GET /version` – Application version and description
   - `GET /metrics/v1/cpu/usage` – CPU usage metrics
   - `GET /metrics/v1/ram/usage` – RAM usage metrics
   - `POST /logs/parse` – Parse and analyze Apache/Nginx logs

For more details, run:

```sh
make help
```

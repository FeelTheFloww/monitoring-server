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

## Before launching any command you must be in your venv
```sh
source .venv/bin/activate
```

## Launch the project
```sh
make help
make run
#or
make debug
```

## Configuration

Environment variable:

- AGENT_ENV: local/production
- AGENT_VERSION: app version, default 1.0.0, endpoint /version
- AGENT_DESCRIPTION: app description
- AGENT_DEBUG: activate debug mode (boolean)

local : enable reload mode (default)
prod : no hot reload

## Usage

Run project with `make debug` and consult url in log for api doc at `/docs` or `/redoc`.

Application is running 2 threads, one for the API to expose metrics and one for collecting metrics.

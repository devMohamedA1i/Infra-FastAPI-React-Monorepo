# infra-fastapi-react-monorepo

Clean monorepo pairing a FastAPI backend, React/Vite frontend, auto-generated OpenAPI TypeScript client, and Docker Compose.

Built in Python for DevOps, application security, and backend infrastructure—container-ready, auditable, and tested offline.

## Problem

Full-stack templates either couple frontend and backend builds or skip typed contracts. This monorepo separates them while generating the client from the backend's OpenAPI schema.

## Quickstart

1. Install backend dependencies:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Run the backend and generate the client:

```bash
infra-fastapi-react-monorepo serve --port 8000 &
curl -s localhost:8000/openapi.json > openapi.json
infra-fastapi-react-monorepo generate-client --openapi openapi.json --output frontend/src/api/client.ts
```

3. Run the frontend:

```bash
npm --prefix frontend install
npm --prefix frontend run dev
```

## Architecture

`backend/` holds the container build context marker, the Python package serves `create_app`, and `frontend/` is an independent Vite app. `generate-client` converts OpenAPI operations into an `ApiClient` class. Docker Compose wires both services.

## Usage

```python
from infra_fastapi_react_monorepo import create_app, generate_client

app = create_app()
print(generate_client(app.openapi())[:120])
```

CLI commands: `serve [--host HOST] [--port PORT]`, `generate-client --openapi PATH --output PATH`, and `validate [--root PATH] [--json]`.

## License

Apache-2.0. See [LICENSE](LICENSE).

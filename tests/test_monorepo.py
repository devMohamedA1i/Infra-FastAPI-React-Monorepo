import json

from fastapi.testclient import TestClient

from infra_fastapi_react_monorepo import create_app, generate_client
from infra_fastapi_react_monorepo.cli import main, validate_layout


def test_backend_crud():
    with TestClient(create_app()) as client:
        assert client.get("/health").status_code == 200
        created = client.post("/items", json={"name": "widget", "quantity": 2})
        assert created.status_code == 201
        item_id = created.json()["id"]
        assert client.get(f"/items/{item_id}").json()["name"] == "widget"
        assert client.get("/items/999").status_code == 404


def test_generate_client():
    schema = {
        "openapi": "3.1.0",
        "paths": {
            "/items": {
                "get": {
                    "responses": {
                        "200": {
                            "description": "ok",
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "array",
                                        "items": {
                                            "type": "object",
                                            "required": ["id"],
                                            "properties": {"id": {"type": "integer"}},
                                        },
                                    }
                                }
                            },
                        }
                    }
                }
            }
        },
    }
    client = generate_client(schema)
    assert "class ApiClient" in client
    assert "async getItems" in client


def test_layout_and_cli(tmp_path, capsys):
    (tmp_path / "backend").mkdir()
    frontend = tmp_path / "frontend" / "src"
    frontend.mkdir(parents=True)
    (tmp_path / "frontend" / "package.json").write_text("{}")
    (frontend / "main.tsx").write_text("export {};\n")
    (tmp_path / "docker-compose.yml").write_text("services: {}\n")
    assert validate_layout(tmp_path)["ok"] is True
    app_schema = create_app().openapi()
    schema_path = tmp_path / "openapi.json"
    schema_path.write_text(json.dumps(app_schema))
    out = tmp_path / "client.ts"
    assert main(["generate-client", "--openapi", str(schema_path), "--output", str(out)]) == 0
    assert "ApiClient" in out.read_text()

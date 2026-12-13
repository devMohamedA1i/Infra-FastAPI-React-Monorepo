"""CLI for infra-fastapi-react-monorepo."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import uvicorn

from . import __version__
from .api import create_app
from .gen96 import generate_client


def build_parser():
    p = argparse.ArgumentParser(
        prog="infra-fastapi-react-monorepo",
        description="Serve the backend and generate its TypeScript client.",
    )
    sub = p.add_subparsers(dest="command", required=True)
    serve = sub.add_parser("serve", help="run the FastAPI backend")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    gen = sub.add_parser("generate-client", help="generate a TypeScript client from OpenAPI JSON")
    gen.add_argument("--openapi", type=Path, required=True)
    gen.add_argument("--output", "-o", type=Path, required=True)
    val = sub.add_parser("validate", help="validate monorepo layout")
    val.add_argument("--root", type=Path, default=Path("."))
    val.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def validate_layout(root):
    required = [
        "backend",
        "frontend/package.json",
        "frontend/src/main.tsx",
        "docker-compose.yml",
    ]
    missing = [rel for rel in required if not (Path(root) / rel).exists()]
    return {"ok": not missing, "missing": missing}


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.command == "serve":
            uvicorn.run(create_app(), host=args.host, port=args.port)
            return 0
        if args.command == "generate-client":
            schema = json.loads(args.openapi.read_text(encoding="utf-8"))
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(generate_client(schema), encoding="utf-8")
            print(f"wrote {args.output}")
            return 0
        result = validate_layout(args.root)
        print(json.dumps(result, indent=2) if args.json else result)
        return 0 if result["ok"] else 1
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

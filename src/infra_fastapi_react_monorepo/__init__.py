"""FastAPI backend plus generated TypeScript client monorepo."""

from .api import create_app
from .gen96 import generate_client

__version__ = "0.1.0"
__all__ = ["create_app", "generate_client"]

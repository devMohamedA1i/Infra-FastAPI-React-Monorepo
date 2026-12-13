"""Demo FastAPI backend for the monorepo template."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class ItemIn(BaseModel):
    name: str = Field(min_length=1)
    quantity: int = Field(default=0, ge=0)


class Item(ItemIn):
    id: int


def create_app():
    app = FastAPI(title="infra-fastapi-react-monorepo", version="0.1.0")
    items: dict[int, Item] = {}
    counter = {"next": 1}

    @app.get("/health")
    async def health():
        return {"status": "ok"}

    @app.get("/items", response_model=list[Item])
    async def list_items():
        return list(items.values())

    @app.post("/items", response_model=Item, status_code=201)
    async def create_item(payload: ItemIn):
        item = Item(id=counter["next"], **payload.model_dump())
        counter["next"] += 1
        items[item.id] = item
        return item

    @app.get("/items/{item_id}", response_model=Item)
    async def get_item(item_id: int):
        item = items.get(item_id)
        if item is None:
            raise HTTPException(status_code=404, detail="item not found")
        return item

    return app

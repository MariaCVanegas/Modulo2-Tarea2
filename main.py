from contextlib import asynccontextmanager

from fastapi import FastAPI

from routers import orders, products
from storage import store


@asynccontextmanager
async def lifespan(app: FastAPI):
    store.load()
    yield


app = FastAPI(
    title="Store API",
    description="Products stored in a BST, orders stored in a Linked List.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(products.router)
app.include_router(orders.router)

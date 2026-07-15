from fastapi import FastAPI

from . import store
from .models import Recipe

# build variant 5
app = FastAPI(title="Recipe service", version="0.1.5")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/recipes")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/recipes")
def create(item: Recipe):
    store.add(item.name)
    return item

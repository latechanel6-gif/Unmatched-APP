from fastapi import FastAPI

from .api.v1.endpoints import hero

app = FastAPI()

app.include_router(hero.router)


@app.get("/")
async def root():
    return {"message": "Hello Bigger Applications!"}

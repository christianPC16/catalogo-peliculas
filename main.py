from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import init_db
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="API Catálogo de Películas",
    lifespan=lifespan,
)

@app.get("/hola")
def hola() -> dict:
    return {"mensaje": "Hola Mundo"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
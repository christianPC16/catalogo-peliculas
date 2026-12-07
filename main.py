from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import init_db
from app.logic import crear_pelicula
from app.modelos import Pelicula, PeliculaCreate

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

@app.post("/items", response_model=Pelicula, status_code=201)
def post_item(pelicula: PeliculaCreate) -> dict:
    """Crear una nueva pelicula en el catalogo"""
    return crear_pelicula(pelicula)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
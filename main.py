from contextlib     import asynccontextmanager
from fastapi        import FastAPI, HTTPException
from app.database   import init_db
from app.logic      import crear_pelicula, listar_peliculas, obtener_pelicula, actualizar_pelicula, eliminar_pelicula
from app.modelos    import Pelicula, PeliculaCreate, PeliculaUpdate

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

@app.get("/items", response_model=list[Pelicula])
def get_items() -> list[dict]:
    """Lista todas las peliculas del catalogo"""
    return listar_peliculas()

@app.get("/items/{item_id}", response_model=Pelicula)
def get_item(item_id: int) -> dict:
    """Obtiene una pelicula por su id"""
    pelicula = obtener_pelicula(item_id)
    if pelicula is None:
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
    return pelicula

@app.put("/items/{item_id}", response_model=Pelicula)
def put_item(item_id: int, pelicula: PeliculaUpdate) -> dict:
    """Actualiza una pelicula existente por su id"""
    actualizada = actualizar_pelicula(item_id, pelicula)
    if actualizada is None:
        raise HTTPException(status_code=404, detail="Elemento no encontrdo")
    return actualizada

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int) -> None:
    """Elimina una pelicula por su id"""
    borrada = eliminar_pelicula(item_id)
    if not borrada:
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
    return None

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
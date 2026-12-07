from contextlib     import asynccontextmanager
from fastapi        import FastAPI, HTTPException, Request
from app.logger     import get_logger
from app.database   import init_db
from app.logic      import crear_pelicula, listar_peliculas, obtener_pelicula, actualizar_pelicula, eliminar_pelicula
from app.modelos    import Pelicula, PeliculaCreate, PeliculaUpdate

logger = get_logger()

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Arrancando API Catálogo de Películas")
    init_db()
    logger.info("Base de datos inicializada")
    yield
    logger.info("Apagando API Catálogo de Películas")

app = FastAPI(
    title="API Catálogo de Películas",
    lifespan=lifespan,
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Registra las peticiones entrantes y las respuestas salientes"""
    logger.info(f"Petición entrante: {request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Respuesta: {response.status_code} para {request.method} {request.url}")
    return response

@app.get("/hola")
def hola() -> dict:
    return {"mensaje": "Hola Mundo"}

@app.post("/items", response_model=Pelicula, status_code=201)
def post_item(pelicula: PeliculaCreate) -> dict:
    """Crear una nueva pelicula en el catalogo"""
    logger.info(f"Creando nueva pelicula: {pelicula.titulo}")
    return crear_pelicula(pelicula)

@app.get("/items", response_model=list[Pelicula])
def get_items() -> list[dict]:
    """Lista todas las peliculas del catalogo"""
    logger.info("Listando todas las peliculas")
    return listar_peliculas()

@app.get("/items/{item_id}", response_model=Pelicula)
def get_item(item_id: int) -> dict:
    """Obtiene una pelicula por su id"""
    logger.info(f"Obteniendo pelicula con id: {item_id}")
    pelicula = obtener_pelicula(item_id)
    if pelicula is None:
        logger.warning(f"Pelicula con id {item_id} no encontrada")
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
    return pelicula

@app.put("/items/{item_id}", response_model=Pelicula)
def put_item(item_id: int, pelicula: PeliculaUpdate) -> dict:
    """Actualiza una pelicula existente por su id"""
    logger.info(f"Actualizando pelicula con id: {item_id}")
    actualizada = actualizar_pelicula(item_id, pelicula)
    if actualizada is None:
        logger.warning(f"Pelicula con id {item_id} no encontrada")
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
    return actualizada

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int) -> None:
    """Elimina una pelicula por su id"""
    logger.info(f"Eliminando pelicula con id: {item_id}")
    borrada = eliminar_pelicula(item_id)
    if not borrada:
        logger.warning(f"Pelicula con id {item_id} no encontrada")
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
    return None

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
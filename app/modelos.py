from pydantic import BaseModel, Field

class PeliculaBase(BaseModel):
    """Campos comunes a todas las variantes de pelicula"""
    titulo: str = Field(min_length=1, descripcion="Título de la película")
    descripcion: str = Field(min_length=1, descripcion="Sinopsis o descripción")
    categoria: str = Field(min_length=1, descripcion="Categoria o genero")
    precio: float = Field(ge=0, descripcion="Precio en euros")

class PeliculaCreate(PeliculaBase):
    """Datos que llegan al crear una pelicula (sin id)"""
    pass

class PeliculaUpdate(PeliculaBase):
    """Datos para actualizar una pelicula existente"""
    pass

class Pelicula(PeliculaBase):
    """pelicula completa tal como se devuelve al cliente (con id)"""
    id: int
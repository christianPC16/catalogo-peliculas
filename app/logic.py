from app.database import get_connection
from app.modelos import PeliculaCreate

def crear_pelicula(pelicula: PeliculaCreate) -> dict:
    """Inserta una pelicula y devuelve el registro creado (con id)"""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO peliculas (titulo, descripcion, categoria, precio)
            VALUES (?,?,?,?)
            """,
            (
                pelicula.titulo,
                pelicula.descripcion,
                pelicula.categoria,
                pelicula.precio,
            ),
        )
        conn.commit()
        nuevo_id = cursor.lastrowid
        fila = conn.execute(
            "SELECT id, titulo, descripcion, categoria, precio FROM peliculas WHERE id = ?",
            (nuevo_id,),
        ).fetchone()
        return dict(fila)
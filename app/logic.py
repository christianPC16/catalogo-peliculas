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

def listar_peliculas() -> list[dict]:
    """Devuelve todas las peliculas del catalogo"""
    with get_connection() as conn:
        filas = conn.execute(
            "SELECT id, titulo, descripcion, categoria, precio FROM peliculas"
        ).fetchall()
        return [dict(fila) for fila in filas]

def obtener_pelicula(pelicula_id: int) -> dict | None:
    """Devuelve una pelicula por id, o NOne si no existe"""
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT id, titulo, descripcion, categoria, precio FROM peliculas WHERE id = ?",
            (pelicula_id,),
        ).fetchone()
        return dict(fila) if fila else None

def actualizar_pelicula(pelicula_id: int, datos: PeliculaCreate) -> dict | None:
    """Actualizar una pelicula por id, devuelve la actualizada o None si no existe"""
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT id FROM peliculas WHERE id = ?", (pelicula_id,)
        ).fetchone()
        if fila is None:
            return None

        conn.execute(
            """
            UPDATE peliculas
            SET titulo = ?, descripcion = ?, categoria = ?, precio = ? WHERE id = ?
            """,
            (
                datos.titulo,
                datos.descripcion,
                datos.categoria,
                datos.precio,
                pelicula_id,
            ),
        )
        conn.commit()
        actualizada = conn.execute(
            "SELECT id, titulo, descripcion, categoria, precio FROM peliculas WHERE id = ?",(pelicula_id,),
        ).fetchone()
        return dict(actualizada)

def eliminar_pelicula(pelicula_id: int) -> bool:
    """Elimina una pelicula por id, devuelve True si existia y False si no"""
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT id FROM peliculas WHERE id = ?", (pelicula_id,)
        ).fetchone()
        if fila is None:
            return False
        conn.execute(
            "DELETE FROM peliculas WHERE id = ?", (pelicula_id,)
        )
        conn.commit()
        return True
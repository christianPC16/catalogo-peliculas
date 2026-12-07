from app.database import get_connection
from app.modelos import PeliculaCreate
from app.logger import get_logger

logger = get_logger()

def crear_pelicula(pelicula: PeliculaCreate) -> dict:
    """Inserta una pelicula y devuelve el registro creado (con id)"""
    try:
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
            logger.info(f"Pelicula creada con id: {nuevo_id}")
            return dict(fila)
    except Exception:
        logger.error(f"Error al crear pelicula: {pelicula.titulo}")
        raise

def listar_peliculas() -> list[dict]:
    """Devuelve todas las peliculas del catalogo"""
    logger.info("Listando todas las peliculas")
    with get_connection() as conn:
        filas = conn.execute(
            "SELECT id, titulo, descripcion, categoria, precio FROM peliculas"
        ).fetchall()
        return [dict(fila) for fila in filas]

def obtener_pelicula(pelicula_id: int) -> dict | None:
    """Devuelve una pelicula por id, o NOne si no existe"""
    logger.info(f"Obteniendo pelicula con id: {pelicula_id}")
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT id, titulo, descripcion, categoria, precio FROM peliculas WHERE id = ?",
            (pelicula_id,),
        ).fetchone()
        return dict(fila) if fila else None

def actualizar_pelicula(pelicula_id: int, datos: PeliculaCreate) -> dict | None:
    """Actualizar una pelicula por id, devuelve la actualizada o None si no existe"""
    logger.info(f"Actualizando pelicula con id: {pelicula_id}")
    try:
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
    except Exception:
        logger.error(f"Error al actualizar pelicula con id: {pelicula_id}")
        raise

def eliminar_pelicula(pelicula_id: int) -> bool:
    """Elimina una pelicula por id, devuelve True si existia y False si no"""
    logger.info(f"Eliminando pelicula con id: {pelicula_id}")
    try:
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
    except Exception:
        logger.error(f"Error al eliminar pelicula con id: {pelicula_id}")
        raise